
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

    log_format = (
        "{time:YYYY-MM-DD HH:mm:ss} | "
        "{level} | {message}"
    )

    # General system log
    logger.add(
        log_folder / "system.log",
        level="INFO",
        filter=lambda record: record["extra"].get("log_type") == "system",
        format=log_format,
    )

    # File monitoring events
    logger.add(
        log_folder / "events.log",
        level="INFO",
        filter=lambda record: record["extra"].get("log_type") == "events",
        format=log_format,
    )

    # Security alerts
    logger.add(
        log_folder / "alerts.log",
        level="INFO",
        filter=lambda record: record["extra"].get("log_type") == "alerts",
        format=log_format,
    )

    # Errors
    logger.add(
        log_folder / "errors.log",
        level="ERROR",
        format=log_format,
    )

    # Audit and response actions
    logger.add(
        log_folder / "audit.log",
        level="INFO",
        filter=lambda record: record["extra"].get("log_type") == "audit",
        format=log_format,
    )

    logger.bind(log_type="system").info(
        "RDRS logging system initialized"
    )

    return logger


if __name__ == "__main__":
    app_logger = setup_logging()

    app_logger.bind(log_type="system").info(
        "Test system message"
    )

    app_logger.bind(log_type="events").info(
        "Test file event"
    )

    app_logger.bind(log_type="alerts").warning(
        "Test security alert"
    )

    app_logger.bind(log_type="audit").info(
        "Test audit action"
    )

    app_logger.error("Test error message")

    print("Logging setup completed successfully!")
