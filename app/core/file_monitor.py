from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
import time

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from loguru import logger

from app.core.database import SessionLocal, initialize_database
from app.core.models import FileEventRecord


@dataclass
class FileEvent:
    event_type: str
    file_path: str
    timestamp: str
    extension: str


class RDRSFileHandler(FileSystemEventHandler):

    def __init__(self):
        self.event_count = 0

    def record_event(self, event_type, file_path):
        path = Path(file_path)

        event = FileEvent(
            event_type=event_type,
            file_path=str(path),
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            extension=path.suffix or "no extension",
        )

        self.event_count += 1

        message = (
            f"{event.event_type} | "
            f"{event.timestamp} | "
            f"{event.file_path} | "
            f"{event.extension}"
        )

        # Save event to SQLite database
        db = SessionLocal()

        try:
            record = FileEventRecord(
                event_type=event.event_type,
                file_path=event.file_path,
                timestamp=datetime.now(),
                extension=event.extension,
            )

            db.add(record)
            db.commit()

        except Exception as error:
            db.rollback()
            logger.error(f"Database error: {error}")
            print(f"Database error: {error}")

        finally:
            db.close()

        logger.bind(log_type="events").info(message)
        print(f"[{self.event_count}] {message}")

    def on_created(self, event):
        if not event.is_directory:
            self.record_event("CREATED", event.src_path)

    def on_modified(self, event):
        if not event.is_directory:
            self.record_event("MODIFIED", event.src_path)

    def on_deleted(self, event):
        if not event.is_directory:
            self.record_event("DELETED", event.src_path)

    def on_moved(self, event):
        if not event.is_directory:
            self.record_event("RENAMED", event.dest_path)


def start_monitoring():
    initialize_database()

    project_root = Path(__file__).resolve().parents[2]
    folder = project_root / "data" / "sandbox"
    folder.mkdir(parents=True, exist_ok=True)

    event_handler = RDRSFileHandler()
    observer = Observer()

    observer.schedule(event_handler, str(folder), recursive=True)
    observer.start()

    print(f"RDRS is monitoring: {folder}")
    print("Press CTRL+C to stop monitoring.")

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        observer.stop()
        print("\nMonitoring stopped.")

    observer.join()


if __name__ == "__main__":
    start_monitoring()