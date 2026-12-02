import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.core.config_loader import load_config
from app.core.logger_config import setup_logging


def test_config_loads():
    config = load_config()

    assert "monitoring" in config
    assert "detection" in config
    assert "threat_scoring" in config
    assert config["response"]["simulation_mode"] is True


def test_logging_initializes():
    app_logger = setup_logging()
    assert app_logger is not None