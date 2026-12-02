from datetime import datetime

from app.core.database import SessionLocal, initialize_database
from app.core.models import IncidentRecord



def create_incident(risk_score, description):

    if risk_score < 40:
        print("Risk score too low. No incident created.")
        return

    db = SessionLocal()

    try:
        if risk_score >= 70:
            title = "High-Risk Security Incident"
        else:
            title = "Medium-Risk Security Incident"

        existing_incident = db.query(IncidentRecord).filter(
            IncidentRecord.status == "OPEN"
        ).first()

        if existing_incident:
            existing_incident.title = title
            existing_incident.description = description
            existing_incident.risk_score = risk_score
            existing_incident.timestamp = datetime.now()

            db.commit()

            print("\nExisting security incident updated!")
            print(f"Incident: {title}")
            print(f"Risk Score: {risk_score}/100")

        else:
            incident = IncidentRecord(
                title=title,
                status="OPEN",
                description=description,
                risk_score=risk_score,
                timestamp=datetime.now()
            )

            db.add(incident)
            db.commit()

            print("\nSecurity incident created successfully!")
            print(f"Incident: {title}")
            print("Status: OPEN")
            print(f"Risk Score: {risk_score}/100")

    except Exception as error:
        db.rollback()
        print(f"Incident database error: {error}")

    finally:
        db.close()


if __name__ == "__main__":
    initialize_database()
    print("Incident manager module ready.")