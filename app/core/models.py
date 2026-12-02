from datetime import datetime

from sqlalchemy import Column, Integer, String, Float, Text, DateTime
from app.core.database import Base


# Table 1: File Monitoring Events
class FileEventRecord(Base):
    __tablename__ = "file_events"

    id = Column(Integer, primary_key=True, index=True)
    event_type = Column(String(50), nullable=False)
    file_path = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.now)
    extension = Column(String(20))


# Table 2: Process Records
class ProcessRecord(Base):
    __tablename__ = "process_records"

    id = Column(Integer, primary_key=True, index=True)
    pid = Column(Integer)
    process_name = Column(String(255))
    cpu_usage = Column(Float)
    memory_usage = Column(Float)
    timestamp = Column(DateTime, default=datetime.now)


# Table 3: Security Alerts
class AlertRecord(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    alert_type = Column(String(100))
    severity = Column(String(50))
    description = Column(Text)
    risk_score = Column(Integer, default=0)
    timestamp = Column(DateTime, default=datetime.now)


# Table 4: Security Incidents
class IncidentRecord(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255))
    status = Column(String(50), default="OPEN")
    description = Column(Text)
    risk_score = Column(Integer, default=0)
    timestamp = Column(DateTime, default=datetime.now)