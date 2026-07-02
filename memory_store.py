import json
import os
from pathlib import Path


ROOT = Path(os.environ["APPDATA"]) / "Yukio" / "memory"
MEMORY_FILE = ROOT / "yukio_memory.json"


def load_memory():
    return json.loads(MEMORY_FILE.read_text(encoding="utf-8"))


def save_memory(data):
    MEMORY_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
