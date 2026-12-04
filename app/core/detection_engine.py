from concurrent.futures import process
from loguru import logger
from app.core.models import ProcessRecord
from app.core.response_manager import simulate_quarantine
from app.core.incident_manager import create_incident
from app.core.models import AlertRecord, IncidentRecord
from app.core.entropy import calculate_file_entropy
from datetime import datetime, timedelta
from pathlib import Path

import yaml

from app.core.database import SessionLocal
from app.core.models import FileEventRecord


PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Load configuration
with open(PROJECT_ROOT / "config.yaml", "r") as file:
    config = yaml.safe_load(file)

EVENT_WINDOW = config["monitoring"]["event_window_seconds"]
CHANGE_THRESHOLD = config["detection"]["modified_files_threshold"]


def detect_rapid_changes():

    db = SessionLocal()

    try:
        # Calculate the time window
        cutoff_time = datetime.now() - timedelta(
            seconds=EVENT_WINDOW
        )

        # Retrieve recent file events
        recent_events = db.query(FileEventRecord).filter(
            FileEventRecord.timestamp >= cutoff_time
        ).all()

        # Count file activity
        change_count = len(recent_events)

        print("\n--- Rapid Change Detection ---")
        print(f"Events in last {EVENT_WINDOW} seconds: {change_count}")
        print(f"Detection threshold: {CHANGE_THRESHOLD}")

        if change_count >= CHANGE_THRESHOLD:
            print("WARNING: Rapid file activity detected!")
            return True

        print("Status: Normal file activity.")
        return False

    finally:
        db.close()

def detect_mass_renames():

    db = SessionLocal()

    try:
        cutoff_time = datetime.now() - timedelta(
            seconds=EVENT_WINDOW
        )

        rename_count = db.query(FileEventRecord).filter(
            FileEventRecord.event_type == "RENAMED",
            FileEventRecord.timestamp >= cutoff_time
        ).count()

        RENAME_THRESHOLD = config["detection"]["rename_threshold"]

        print("\n--- Mass Rename Detection ---")
        print(f"Rename events in last {EVENT_WINDOW} seconds: {rename_count}")
        print(f"Detection threshold: {RENAME_THRESHOLD}")

        if rename_count >= RENAME_THRESHOLD:
            print("WARNING: Mass file renaming detected!")
            return True

        print("Status: Normal rename activity.")
        return False

    finally:
        db.close()

def detect_high_entropy():

    db = SessionLocal()

    try:
        cutoff_time = datetime.now() - timedelta(
            seconds=EVENT_WINDOW
        )

        recent_events = db.query(FileEventRecord).filter(
            FileEventRecord.timestamp >= cutoff_time,
            FileEventRecord.event_type.in_(["CREATED", "MODIFIED"])
        ).all()

        ENTROPY_THRESHOLD = config["detection"]["entropy_threshold"]

        print("\n--- High Entropy Detection ---")
        print(f"Entropy threshold: {ENTROPY_THRESHOLD}")

        suspicious_files = []

        checked_paths = set()

        for event in recent_events:

            file_path = event.file_path

            if file_path in checked_paths:
                continue

            checked_paths.add(file_path)

            path = Path(file_path)

            if not path.is_file():
                continue

            try:
                entropy = calculate_file_entropy(str(path))

                print(
                    f"{path.name} | Entropy: {entropy:.2f}"
                )

                if entropy >= ENTROPY_THRESHOLD:
                    suspicious_files.append(
                        (file_path, entropy)
                    )

            except Exception as error:
                print(f"Could not check {path.name}: {error}")

        if suspicious_files:
            print("\nWARNING: High entropy files detected!")

            for file_path, entropy in suspicious_files:
                print(f"{file_path} | Entropy: {entropy:.2f}")

            return suspicious_files

        print("Status: No high entropy files detected.")
        return []

    finally:
        db.close()

def save_alert(score, description):

    db = SessionLocal()

    try:
        if score >= 70:
            severity = "HIGH"
        elif score >= 40:
            severity = "MEDIUM"
        else:
            severity = "LOW"

        alert = AlertRecord(
            alert_type="Suspicious File Activity",
            severity=severity,
            description=description,
            risk_score=score
        )

        db.add(alert)
        db.commit()

        logger.bind(log_type="alerts").warning(
            f"Security Alert | Severity: {severity} | "
            f"Risk Score: {score}/100 | {description}"
        )

        print("\nSecurity alert saved successfully!")
        print(f"Severity: {severity}")
        print(f"Risk Score: {score}/100")

    except Exception as error:
        db.rollback()
        print(f"Alert database error: {error}")

    finally:
        db.close()

def detect_cpu_spike():

    db = SessionLocal()

    try:
        cutoff_time = datetime.now() - timedelta(
            seconds=EVENT_WINDOW
        )

        recent_processes = db.query(ProcessRecord).filter(
            ProcessRecord.timestamp >= cutoff_time
        ).all()

        CPU_THRESHOLD = config["detection"]["cpu_threshold"]

        print("\n--- CPU Spike Detection ---")
        print(f"CPU threshold: {CPU_THRESHOLD}%")

        suspicious_processes = []

        for process in recent_processes:

         if (
            process.process_name != "System Idle Process"
            and process.cpu_usage is not None
            and process.cpu_usage >= CPU_THRESHOLD
        ):

                suspicious_processes.append(process)

                print(
                    f"WARNING: High CPU usage detected! "
                    f"Process: {process.process_name} | "
                    f"PID: {process.pid} | "
                    f"CPU: {process.cpu_usage}%"
                )

        if suspicious_processes:
            return True

        print("Status: Normal CPU usage.")
        return False

    finally:
        db.close()

def calculate_threat_score():

    print("\n========== THREAT SCORING ==========")

    # Run all detection rules
    rapid_detected = detect_rapid_changes()
    rename_detected = detect_mass_renames()
    entropy_detected = detect_high_entropy()
    cpu_detected = detect_cpu_spike()

    # Load threat scoring weights
    weights = config["threat_scoring"]

    score = 0

    if rapid_detected:
        score += weights["rapid_changes"]

    if rename_detected:
        score += weights["mass_rename"]

    if entropy_detected:
        score += weights["high_entropy"]

    if cpu_detected:
        score += weights["cpu_spike"]

    # Keep score between 0 and 100
    score = min(score, 100)

    print("\n---------- RESULT ----------")
    print(f"Risk Score: {score}/100")

    if score >= 70:
        risk_level = "HIGH"
    elif score >= 40:
        risk_level = "MEDIUM"
    elif score > 0:
        risk_level = "LOW"
    else:
        risk_level = "SAFE"

    print(f"Risk Level: {risk_level}")

    # Save alert only if suspicious activity is detected
    if score >= 40:
        description = (
            f"Suspicious file activity detected. "
            f"Risk level: {risk_level}. "
            f"Risk score: {score}/100."
        )

        db = SessionLocal()

        try:
            recent_alert = db.query(AlertRecord).filter(
                AlertRecord.timestamp >= datetime.now() - timedelta(seconds=120)
            ).first()

            if not recent_alert:
                save_alert(score, description)

        finally:
            db.close()

        create_incident(score, description)
    
    # Simulated quarantine for high-entropy files
    # High-risk response
    if score >= 70 and entropy_detected:

        print("\n========== HIGH-RISK RESPONSE ==========")

        for file_path, entropy in entropy_detected:

            print(f"Responding to suspicious file: {file_path}")

            simulate_quarantine(file_path)

    return score


if __name__ == "__main__":
    calculate_threat_score()