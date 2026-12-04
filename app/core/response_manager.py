from pathlib import Path
from datetime import datetime
import shutil

from app.core.config_loader import load_config
from app.core.logger_config import logger


def simulate_quarantine(file_path):

    config = load_config()

    source = Path(file_path)

    if not source.exists() or not source.is_file():
        print(f"File not found: {source}")
        return False

    if not config["response"]["simulation_mode"]:
        print("Simulation mode is disabled. No action taken.")
        return False

    project_root = Path(__file__).resolve().parents[2]

    quarantine_folder = project_root / config["response"]["quarantine_folder"]
    quarantine_folder.mkdir(parents=True, exist_ok=True)

    destination = quarantine_folder / source.name

    # Avoid overwriting an existing quarantine copy
    if destination.exists():
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        destination = quarantine_folder / f"{source.stem}_{timestamp}{source.suffix}"

    try:
        shutil.copy2(source, destination)

        message = (
            f"SIMULATED QUARANTINE | "
            f"Original: {source} | "
            f"Copy: {destination}"
        )

        logger.bind(log_type="audit").info(message)

        print("\nSimulated quarantine successful!")
        print(f"Original file: {source}")
        print(f"Quarantine copy: {destination}")
        print("Original file remains untouched.")

        return True

    except Exception as error:
        logger.error(f"Quarantine simulation error: {error}")
        print(f"Error: {error}")
        return False


if __name__ == "__main__":
    print("RDRS simulated response manager ready.")