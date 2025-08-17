import time, json, threading, traceback
from datetime import datetime
from pathlib import Path

from config import (
    DATA_DIR, SHOT_DIR, LOG_FILE, POLL_SECONDS, SCREENSHOT_INTERVAL,
    HEARTBEAT_INTERVAL, IDLE_THRESHOLD_SECONDS
)
from collectors.system import device_id, device_info
from collectors.activity import get_idle_seconds, get_active_window_info
from collectors.screenshot import capture_jpeg
from transport.api import safe_send_event, flush_spool_events, safe_send_shot,flush_spool_shots

DATA_DIR.mkdir(parents=True, exist_ok=True)

def log(msg: str):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    LOG_FILE.write_text(
        (LOG_FILE.read_text(encoding="utf-8") if LOG_FILE.exists() else "") +
        f"[{ts}] {msg}\n",
        encoding="utf-8"
    )

def event_base():
    return {
        "ts": datetime.utcnow().isoformat() + "Z",
        "device_id": device_id(),
        **device_info()
    }

def heartbeat_loop():
    while True:
        try:
            payload = {**event_base(), "type": "heartbeat"}
            safe_send_event(payload)
            flush_spool_events()  
            flush_spool_shots()
        except Exception as e:
            log("heartbeat error: " + str(e))
        time.sleep(HEARTBEAT_INTERVAL)

def poll_loop():
    last_shot = 0
    while True:
        try:
            idle = get_idle_seconds()
            active = get_active_window_info()
            payload = {
                **event_base(),
                "type": "activity",
                "idle_seconds": idle,
                "active_title": active["title"],
                "active_process": active["process"],
                "is_idle": idle >= IDLE_THRESHOLD_SECONDS,
            }
            safe_send_event(payload)

            now = time.time()
            if now - last_shot >= SCREENSHOT_INTERVAL:
                path = capture_jpeg(SHOT_DIR)
                meta = {**event_base(), "type": "screenshot", "path": str(path.name)}
                
                safe_send_shot(path,meta)
                # if not upload_shot(path, meta):
                #     log(f"upload failed for {path.name}, spooling...")
                #     add_shot_spool(meta, path)
                last_shot = now

        except Exception:
            log("poll error:\n" + traceback.format_exc())
        time.sleep(POLL_SECONDS)

def main():
    log("agent start")
    # Optional login event
    safe_send_event({**event_base(), "type": "login"})
    threading.Thread(target=heartbeat_loop, daemon=True).start()
    poll_loop()

if __name__ == "__main__":
    main()
