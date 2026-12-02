
import os
import psutil
from datetime import datetime

from app.core.database import SessionLocal, initialize_database
from app.core.models import ProcessRecord


def collect_processes():

    initialize_database()

    db = SessionLocal()
    process_count = 0

    # Get the current RDRS process ID
    current_pid = os.getpid()

    # Get the number of logical CPU cores
    cpu_count = psutil.cpu_count(logical=True) or 1

    print("\nCollecting running process information...\n")

    try:
        for process in psutil.process_iter(
            ['pid', 'name', 'memory_info']
        ):
            try:
                info = process.info

                pid = info['pid']
                name = info['name'] or "Unknown"

                # Exclude RDRS itself
                if pid == current_pid:
                    continue

                # Exclude Windows System Idle Process
                if name == "System Idle Process":
                    continue

                # Measure and normalize CPU usage
                raw_cpu_usage = process.cpu_percent(interval=None)
                cpu_usage = round(raw_cpu_usage / cpu_count, 2)

                # Memory usage in MB
                memory_info = info['memory_info']

                memory_usage = (
                    memory_info.rss / (1024 * 1024)
                    if memory_info else 0
                )

                # Create database record
                record = ProcessRecord(
                    pid=pid,
                    process_name=name,
                    cpu_usage=cpu_usage,
                    memory_usage=round(memory_usage, 2),
                    timestamp=datetime.now()
                )

                db.add(record)
                process_count += 1

                # Display first 10 processes
                if process_count <= 10:
                    print(
                        f"PID: {pid} | "
                        f"Name: {name} | "
                        f"CPU: {cpu_usage}% | "
                        f"Memory: {memory_usage:.2f} MB"
                    )

            except (
                psutil.NoSuchProcess,
                psutil.AccessDenied,
                psutil.ZombieProcess
            ):
                continue

        db.commit()

        print(f"\nTotal processes recorded: {process_count}")
        print("Process information saved to database.")

    except Exception as error:
        db.rollback()
        print(f"Error: {error}")

    finally:
        db.close()


if __name__ == "__main__":
    collect_processes()
