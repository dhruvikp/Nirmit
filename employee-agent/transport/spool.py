import json
import time
from pathlib import Path
from typing import Dict, Any
from config import SPOOL_DIR

SPOOL_DIR.mkdir(parents=True, exist_ok=True)
SPOOL_FILE = SPOOL_DIR / "events.jsonl"  # JSON Lines format (one JSON per line)


def add_event(record: Dict[str, Any]) -> None:
    """Append an event to the spool file."""
    print(f"Spooling event: {record}")
    with SPOOL_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")


def iter_events():
    """Yield events from the spool file, in order."""
    if not SPOOL_FILE.exists():
        return
    with SPOOL_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                yield json.loads(line.strip())
            except json.JSONDecodeError:
                continue  # skip bad line


def remove_event():
    """Clear the spool file after flushing."""
    if SPOOL_FILE.exists():
        SPOOL_FILE.unlink(missing_ok=True)
