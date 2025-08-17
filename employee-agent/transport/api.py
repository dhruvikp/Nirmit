import requests, time
from pathlib import Path
from typing import Dict, Any
from config import EVENT_URL, SHOT_URL, SPOOL_DIR
from .spool import add_event, iter_events, remove_event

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
            r = requests.post(SHOT_URL, files=files, data={"meta": str(meta)}, timeout=30)
        return r.status_code < 300
    except Exception:
        return False

def flush_spool():
    for p in list(iter_events()):
        try:
            payload = p.read_text(encoding="utf-8")
            ok = post_event(eval(payload) if payload.startswith("{") else payload)  # simple
            if ok:
                remove_event()
        except Exception:
            # give up this round
            break

def safe_send_event(payload: Dict[str, Any]):
    if not post_event(payload):
        add_event(payload)
