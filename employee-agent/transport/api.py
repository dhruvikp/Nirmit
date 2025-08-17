import requests, json
from pathlib import Path
from typing import Dict, Any
from config import EVENT_URL, SHOT_URL, SPOOL_DIR
from .spool import add_event, iter_events, clear_events, add_shot, iter_shots, clear_shots

DEFAULT_TIMEOUT = 6


def post_event(payload: Dict[str, Any]) -> bool:
    try:
        r = requests.post(EVENT_URL, json=payload, timeout=DEFAULT_TIMEOUT)
        return r.status_code < 300
    except Exception:
        return False


def upload_shot(path: Path, meta: Dict[str, Any]) -> bool:
    try:
        with path.open("rb") as f:
            files = {"file": (path.name, f, "image/jpeg")}
            r = requests.post(SHOT_URL, files=files, data={"meta": json.dumps(meta)}, timeout=30)
        return r.status_code < 300
    except Exception:
        return False


def flush_spool_events():
    """Flush events and keep only failed ones in the spool."""
    if not Path(SPOOL_DIR / "events.jsonl").exists():
        return

    failed_events = []
    for event in iter_events():
        try:
            if not post_event(event):
                failed_events.append(event)
        except Exception as e:
            print(f"Failed to send event {event}: {e}")
            failed_events.append(event)

    if failed_events:
        # overwrite spool with failed events
        with open(SPOOL_DIR / "events.jsonl", "w", encoding="utf-8") as f:
            for event in failed_events:
                f.write(json.dumps(event) + "\n")
    else:
        # all sent successfully
        clear_events()


def flush_spool_shots():
    """Flush screenshots and keep only failed ones in the spool."""
    if not Path(SPOOL_DIR / "shots.jsonl").exists():
        return

    failed_shots = []
    for shot in iter_shots():
        try:
            path = Path(shot.get("path"))
            meta = shot.get("meta")
            if not path.exists() or not upload_shot(path, meta):
                failed_shots.append(shot)
        except Exception as e:
            print(f"Failed to send shot {shot}: {e}")
            failed_shots.append(shot)

    if failed_shots:
        # overwrite spool with failed shots
        with open(SPOOL_DIR / "shots.jsonl", "w", encoding="utf-8") as f:
            for shot in failed_shots:
                f.write(json.dumps(shot) + "\n")
    else:
        # all sent successfully
        clear_shots()


def safe_send_event(payload: Dict[str, Any]):
    if not post_event(payload):
        add_event(payload)


def safe_send_shot(path: Path, meta: Dict[str, Any]):
    if not upload_shot(path, meta):
        add_shot(meta, path)
