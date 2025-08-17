from pathlib import Path
import os

# --- Server endpoints (replace with your backend later) ---
SERVER_BASE = os.getenv("SERVER_BASE", "http://127.0.0.1:8000")
EVENT_URL   = f"{SERVER_BASE}/logs"
SHOT_URL    = f"{SERVER_BASE}/screenshot"

# --- Intervals (seconds) ---
POLL_SECONDS           = 60        # send active window + idle status
SCREENSHOT_INTERVAL    = 3600      # 1 hour
HEARTBEAT_INTERVAL     = 300       # 5 min

# --- Local paths ---
DATA_DIR   = Path(os.getenv("AGENT_DATA_DIR", str(Path.home() / ".employee_agent")))
SPOOL_DIR  = DATA_DIR / "spool"
SHOT_DIR   = DATA_DIR / "shots"
LOG_FILE   = DATA_DIR / "agent.log"

# --- Misc ---
IDLE_THRESHOLD_SECONDS = 300       # 5 minutes considered idle (not movement of keyboard or mouse )
MAX_SPOOL_FILES        = 5000
