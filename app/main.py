import threading
import uvicorn

import time
from app.core.detection_engine import calculate_threat_score
from app.core.process_monitor import collect_processes

def automatic_detection():
    while True:
        try:
            collect_processes()
            calculate_threat_score()
            time.sleep(30)

        except Exception as e:
            logger.error(f"Automatic detection error: {e}")
            time.sleep(30)

from app.core.database import initialize_database
from app.core.file_monitor import start_monitoring
from app.core.logger_config import logger


def start_system():

    print("\n===================================")
    print(" RDRS - Ransomware Detection System")
    print("===================================\n")

    logger.info("RDRS system starting...")

    # Initialize database
    initialize_database()

    print("Database initialized.")

    # Start file monitoring in background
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
    print("API Docs:  http://127.0.0.1:8000/docs")

    logger.info("File monitoring thread started.")

    # Start API server
    uvicorn.run(
        "app.api.main:app",
        host="127.0.0.1",
        port=8000,
        reload=False
    )


if __name__ == "__main__":
    start_system()