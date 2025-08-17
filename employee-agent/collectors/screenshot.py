from mss import mss
from PIL import Image
from pathlib import Path
import time, io

def capture_jpeg(save_dir: Path) -> Path:
    save_dir.mkdir(parents=True, exist_ok=True)
    ts = int(time.time())
    raw_path = save_dir / f"{ts}.png"
    jpg_path = save_dir / f"{ts}.jpg"

    with mss() as sct:
        sct.shot(mon=-1, output=str(raw_path))  # full virtual screen

    # Convert to JPEG (smaller)
    img = Image.open(raw_path).convert("RGB")
    img.save(jpg_path, format="JPEG", quality=70, optimize=True)
    raw_path.unlink(missing_ok=True)
    return jpg_path
