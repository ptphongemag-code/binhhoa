"""Canh giờ video: mỗi cảnh dài theo các câu đọc trong voice/."""
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np

SR = 44100
FPS = 30
SAY = {}     # mã câu -> giây bắt đầu đọc
SCENES = {}  # tên cảnh -> (giây bắt đầu, giây kết thúc)


@lru_cache(None)
def clip(key):
    path = Path(__file__).parent / "voice" / f"{key}.flac"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def dur(key):
    return len(clip(key)) / SR


def _scene(start, name, keys, lead, gap, tail):
    """Xếp các câu của một cảnh: nghỉ đầu cảnh, nghỉ giữa câu, nghỉ cuối cảnh."""
    t = start + lead
    for k in keys:
        SAY[k] = t
        t += dur(k) + gap
    end = round((t - gap + tail) * FPS) / FPS
    SCENES[name] = (start, end)
    return end


END = _scene(0, "mo", ["mo"], 0.2, 0, 0.25)
for i in range(1, 5):
    END = _scene(END, f"gt{i}", [f"gt{i}"], 0.1, 0, 0.15)
    END = _scene(END, f"tv{i}", [f"hoi{i}", f"dap{i}"], 0.3, 0.15, 0.4)
END = _scene(END, "deal", ["deal"], 0.15, 0, 0.3)
END = _scene(END, "bang", ["apple", "dt"], 1.1, 0.25, 0.6)
END = _scene(END, "ket", ["cho", "dc", "sdt"], 0.15, 0.25, 1.5)
