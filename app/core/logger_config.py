from pathlib import Path
from loguru import logger
import yaml


BASE_DIR = Path(__file__).resolve().parents[2]
CONFIG_PATH = BASE_DIR / "config.yaml"


def setup_logging():
    """Configure separate logs for RDRS."""

    with CONFIG_PATH.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    log_folder = BASE_DIR / config["logging"]["folder"]
    log_folder.mkdir(parents=True, exist_ok=True)

    logger.remove()

    log_files = {
        "system": "system.log",
        "events": "events.log",
        "alerts": "alerts.log",
        "errors": "errors.log",
        "audit": "audit.log",
    }

    for name, filename in log_files.items():
        logger.add(
            log_folder / filename,
            rotation="1 MB",
            level="DEBUG" if name == "events" else "INFO",
            format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
        )

    logger.info("RDRS logging system initialized")

    return logger


if __name__ == "__main__":
    app_logger = setup_logging()

    app_logger.info("Test information message")
    app_logger.warning("Test warning message")
    app_logger.error("Test error message")

    print("Logging setup completed successfully!")