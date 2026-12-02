from app.core.detection_engine import calculate_threat_score
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
from app.core.models import FileEventRecord
from app.core.database import SessionLocal
from app.core.models import AlertRecord, IncidentRecord
from fastapi import FastAPI

app = FastAPI(
    title="RDRS API",
    description="Ransomware Detection and Response System API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "RDRS API is running",
        "system": "Ransomware Detection and Response System",
        "status": "active"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.get("/alerts")
def get_alerts():

    db = SessionLocal()

    try:
        alerts = db.query(AlertRecord).order_by(
            AlertRecord.timestamp.desc()
        ).all()

        return [
            {
                "id": alert.id,
                "alert_type": alert.alert_type,
                "severity": alert.severity,
                "risk_score": alert.risk_score,
                "description": alert.description,
                "timestamp": str(alert.timestamp)
            }
            for alert in alerts
        ]

    finally:
        db.close()

@app.get("/incidents")
def get_incidents():

    db = SessionLocal()

    try:
        incidents = db.query(IncidentRecord).order_by(
            IncidentRecord.timestamp.desc()
        ).all()

        return [
            {
                "id": incident.id,
                "title": incident.title,
                "status": incident.status,
                "risk_score": incident.risk_score,
                "description": incident.description,
                "timestamp": str(incident.timestamp)
            }
            for incident in incidents
        ]

    finally:
        db.close()

@app.get("/stats")
def get_stats():

    db = SessionLocal()

    try:
        total_events = db.query(FileEventRecord).count()
        total_alerts = db.query(AlertRecord).count()
        total_incidents = db.query(IncidentRecord).count()

        high_alerts = db.query(AlertRecord).filter(
            AlertRecord.severity == "HIGH"
        ).count()

        medium_alerts = db.query(AlertRecord).filter(
            AlertRecord.severity == "MEDIUM"
        ).count()

        low_alerts = db.query(AlertRecord).filter(
            AlertRecord.severity == "LOW"
        ).count()

        open_incidents = db.query(IncidentRecord).filter(
            IncidentRecord.status == "OPEN"
        ).count()

        return {
            "total_file_events": total_events,
            "total_alerts": total_alerts,
            "total_incidents": total_incidents,
            "high_alerts": high_alerts,
            "medium_alerts": medium_alerts,
            "low_alerts": low_alerts,
            "open_incidents": open_incidents
        }

    finally:
        db.close()

@app.get("/dashboard")
def dashboard():
    dashboard_path = Path(__file__).resolve().parents[1] / "static" / "dashboard.html"
    return FileResponse(dashboard_path)

@app.post("/detect")
def run_detection():
    score = calculate_threat_score()

    return {
        "message": "Detection completed",
        "risk_score": score
    }

@app.put("/incidents/{incident_id}/close")
def close_incident(incident_id: int):

    db = SessionLocal()

    try:
        incident = db.query(IncidentRecord).filter(
            IncidentRecord.id == incident_id
        ).first()

        if not incident:
            return {
                "message": "Incident not found"
            }

        incident.status = "CLOSED"
        db.commit()

        return {
            "message": "Incident closed successfully",
            "incident_id": incident.id,
            "status": incident.status
        }

    finally:
        db.close()