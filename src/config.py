from pathlib import Path
import json

CONFIG_PATH = Path(__file__).parent.parent / "config" / "config.json"

def load_config():
    with open(CONFIG_PATH, "r") as f:
        config = json.load(f)
    return config