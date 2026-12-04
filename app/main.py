
import threading
import uvicorn
import time

from loguru import logger

from app.core.detection_engine import calculate_threat_score
from app.core.process_monitor import collect_processes
from app.core.database import initialize_database
from app.core.file_monitor import start_monitoring
from app.core.logger_config import setup_logging


def automatic_detection():
    while True:
        try:
            collect_processes()
            calculate_threat_score()
            time.sleep(30)

        except Exception as e:
            logger.bind(log_type="system").error(
                f"Automatic detection error: {e}"
            )
            time.sleep(30)


def start_system():

    setup_logging()

    print("\n===================================")
    print(" RDRS - Ransomware Detection System")
    print("===================================\n")

    logger.bind(log_type="system").info(
        "RDRS system starting..."
    )

    initialize_database()

    print("Database initialized.")

    monitor_thread = threading.Thread(
        target=start_monitoring,
        daemon=True
    )
    monitor_thread.start()

    detection_thread = threading.Thread(
        target=automatic_detection,
        daemon=True
    )
    detection_thread.start()

    print("Automatic detection started.")
    print("File monitor started.")
    print("Starting RDRS API server...")
    print("Dashboard: http://127.0.0.1:8000/dashboard")
    print("API Docs: http://127.0.0.1:8000/docs")

    logger.bind(log_type="system").info(
        "File monitoring thread started."
    )

    uvicorn.run(
        "app.api.main:app",
        host="127.0.0.1",
        port=8000,
        reload=False
    )


if __name__ == "__main__":
    start_system()
