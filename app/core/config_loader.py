from pathlib import Path
import yaml


CONFIG_PATH = Path(__file__).resolve().parents[2] / "config.yaml"


def load_config():
    """Load project configuration from config.yaml."""

    with CONFIG_PATH.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    return config


if __name__ == "__main__":
    settings = load_config()
    print("Configuration loaded successfully!")
    print(settings)