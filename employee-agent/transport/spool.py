import json
from pathlib import Path
from typing import Dict, Any
from config import SPOOL_DIR

SPOOL_DIR.mkdir(parents=True, exist_ok=True)

SPOOL_EVENTS_FILE = SPOOL_DIR / "events.jsonl"
SPOOL_SHOTS_FILE = SPOOL_DIR / "shots.jsonl"


def add_event(record: Dict[str, Any]) -> None:
    """Append an event to the spool file."""
    print(f"Spooling event: {record}")
    with SPOOL_EVENTS_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")


def add_shot(meta: Dict[str, Any], path: Path) -> None:
    """Append a screenshot record to the shots spool file."""
    record = {"kind": "screenshot", "meta": meta, "path": str(path)}
    with SPOOL_SHOTS_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")


def iter_events():
    """Yield events from the spool file, in order."""
    if not SPOOL_EVENTS_FILE.exists():
        return
    with SPOOL_EVENTS_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                yield json.loads(line.strip())
            except json.JSONDecodeError:
                continue


def iter_shots():
    """Yield screenshots from the spool file, in order."""
    if not SPOOL_SHOTS_FILE.exists():
        return
    with SPOOL_SHOTS_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                yield json.loads(line.strip())
            except json.JSONDecodeError:
                continue


def clear_events():
    """Clear events spool file."""
    if SPOOL_EVENTS_FILE.exists():
        SPOOL_EVENTS_FILE.unlink(missing_ok=True)


def clear_shots():
    """Clear shots spool file."""
    if SPOOL_SHOTS_FILE.exists():
        SPOOL_SHOTS_FILE.unlink(missing_ok=True)
