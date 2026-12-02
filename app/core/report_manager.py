import json
from pathlib import Path
from app.core.database import SessionLocal
from app.core.models import AlertRecord, IncidentRecord


def generate_security_report():

    db = SessionLocal()

    try:
        alerts = db.query(AlertRecord).order_by(
            AlertRecord.timestamp.desc()
        ).all()

        incidents = db.query(IncidentRecord).order_by(
            IncidentRecord.timestamp.desc()
        ).all()

        print("\n========== RDRS SECURITY REPORT ==========")

        print(f"\nTotal Alerts: {len(alerts)}")
        print(f"Total Incidents: {len(incidents)}")

        print("\n---------- ALERTS ----------")

        for alert in alerts:
            print(f"\nAlert ID: {alert.id}")
            print(f"Type: {alert.alert_type}")
            print(f"Severity: {alert.severity}")
            print(f"Risk Score: {alert.risk_score}/100")
            print(f"Description: {alert.description}")
            print(f"Time: {alert.timestamp}")

        print("\n---------- INCIDENTS ----------")

        for incident in incidents:
            print(f"\nIncident ID: {incident.id}")
            print(f"Title: {incident.title}")
            print(f"Status: {incident.status}")
            print(f"Risk Score: {incident.risk_score}/100")
            print(f"Description: {incident.description}")
            print(f"Time: {incident.timestamp}")

        print("\n========== REPORT COMPLETE ==========")

    except Exception as error:
        print(f"Report generation error: {error}")

    finally:
        db.close()

def export_json_report():

    db = SessionLocal()

    try:
        alerts = db.query(AlertRecord).all()
        incidents = db.query(IncidentRecord).all()

        report = {
            "generated_at": str(__import__("datetime").datetime.now()),
            "total_alerts": len(alerts),
            "total_incidents": len(incidents),

            "alerts": [
                {
                    "id": alert.id,
                    "type": alert.alert_type,
                    "severity": alert.severity,
                    "risk_score": alert.risk_score,
                    "description": alert.description,
                    "timestamp": str(alert.timestamp)
                }
                for alert in alerts
            ],

            "incidents": [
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
        }

        project_root = Path(__file__).resolve().parents[2]
        reports_folder = project_root / "reports"
        reports_folder.mkdir(parents=True, exist_ok=True)

        report_path = reports_folder / "security_report.json"

        with open(report_path, "w") as file:
            json.dump(report, file, indent=4)

        print("\nJSON report exported successfully!")
        print(f"Report location: {report_path}")

    except Exception as error:
        print(f"JSON export error: {error}")

    finally:
        db.close()

if __name__ == "__main__":
    generate_security_report()
    export_json_report()