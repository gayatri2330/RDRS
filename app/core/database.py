from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Database file location
DATABASE_PATH = PROJECT_ROOT / "data" / "rdrs.db"

# Ensure data folder exists
DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

# SQLite database connection
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

Base = declarative_base()


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


def initialize_database():
    from app.core import models

    Base.metadata.create_all(bind=engine)

    print("RDRS database initialized successfully!")
    print("All database tables created.")
    print(f"Database location: {DATABASE_PATH}")

if __name__ == "__main__":
    initialize_database()