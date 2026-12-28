#!/usr/bin/env python3
"""Tạo giọng đọc từ script.py vào voice/*.flac.

    python3 voice.py THU_MUC_GIONG THU_MUC_NHAN_DANG [mã câu ...]

Cần: pip install sherpa-onnx soundfile numpy, và hai bộ mô hình ghi trong README.
Mỗi câu được đọc nhiều lần; bộ nhận dạng nghe lại từng bản (cả khi có tiếng ồn)
và giữ bản sai ít chữ nhất. Không ghi mã câu thì tạo lại tất cả.
"""
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from glob import glob
from pathlib import Path

import numpy as np
import sherpa_onnx as so
import soundfile as sf

from script import LINES, SLOW, VOICES

OUT = Path(__file__).parent / "voice"
SPEEDS = {"binhluan": (1.25, 1.3, 1.3, 1.35, 1.35, 1.4)}
SPEEDS_OTHER = (1.15, 1.2, 1.2, 1.25, 1.25, 1.3)
SPEEDS_SLOW = (1.05, 1.1, 1.1, 1.15, 1.15, 1.2)
# Chữ phiên âm trong script.py và cách bộ nhận dạng viết ra
SAME = [("ép-pồ", "apple"), ("an-đroi", "androi"), ("laptopin", "laptop win"),
        ("laptop windo", "laptop win đâu"), ("laptop indo", "laptop win đâu")]


def words(s):
    s = s.lower()
    for a, b in SAME:
        s = s.replace(a, b)
    return re.sub(r"[^\w\s]", " ", s).split()


def wer(ref, hyp):
    d = list(range(len(hyp) + 1))
    for i, a in enumerate(ref, 1):
        prev, d[0] = d[0], i
        for j, b in enumerate(hyp, 1):
            prev, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, prev + (a != b))
    return d[-1] / len(ref)


def tighten(x, sr, gap=0.2, pad=0.02, db=-40):
    """Cắt lặng hai đầu, rút khoảng nghỉ giữa câu xuống tối đa `gap` giây."""
    n = int(0.01 * sr)
    rms = np.sqrt((x[: len(x) // n * n].reshape(-1, n) ** 2).mean(1))
    loud = np.where(rms > rms.max() * 10 ** (db / 20))[0]
    runs = np.split(loud, np.where(np.diff(loud) > gap / 0.01)[0] + 1)
    fade = np.linspace(0, 1, int(pad * sr))
    parts = []
    for r in runs:
        half = int(gap / 2 * sr) if len(runs) > 1 else 0
        a = max(0, r[0] * n - (half if parts else len(fade)))
        b = min(len(x), (r[-1] + 1) * n + (half if r is not runs[-1] else 3 * len(fade)))
        p = x[a:b].copy()
        p[: len(fade)] *= fade
        p[-len(fade):] *= fade[::-1]
        parts.append(p)
    return np.concatenate(parts)


def level(x, sr, target=-20):
    """Đưa các giọng về cùng độ to (RMS phần có tiếng)."""
    n = int(0.05 * sr)
    p = (x[: len(x) // n * n].reshape(-1, n) ** 2).mean(1)
    y = x * 10 ** (target / 20) / np.sqrt(p[p > p.max() * 0.01].mean())
    return np.clip(y, -0.97, 0.97)


def init(tts_dir, asr_dir):
    global tts, asr
    m = lambda f: glob(f"{tts_dir}/{f}")[0]
    tts = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(
        supertonic=so.OfflineTtsSupertonicModelConfig(
            duration_predictor=m("duration_predictor*.onnx"), text_encoder=m("text_encoder*.onnx"),
            vector_estimator=m("vector_estimator*.onnx"), vocoder=m("vocoder*.onnx"),
            tts_json=m("tts.json"), unicode_indexer=m("unicode_indexer.bin"), voice_style=m("voice.bin")),
        num_threads=1)))
    a = lambda f: glob(f"{asr_dir}/{f}")[0]
    asr = so.OfflineRecognizer.from_transducer(
        encoder=a("encoder*.onnx"), decoder=a("decoder*.onnx"), joiner=a("joiner*.onnx"),
        tokens=a("tokens.txt"), num_threads=1, decoding_method="modified_beam_search")


def hear(x, sr):
    s = asr.create_stream()
    s.accept_waveform(sr, np.pad(x, (sr // 10, sr // 3)))
    asr.decode_stream(s)
    return s.result.text.lower()


def take(job):
    (key, who, text), k, speed = job
    g = so.GenerationConfig()
    g.sid, g.num_steps, g.speed = VOICES[who], 16, speed
    g.extra["lang"] = "vi"
    a = tts.generate(text, g)
    x, sr = np.array(a.samples, np.float32), a.sample_rate
    x = level(tighten(x, sr), sr).astype(np.float32)
    ref, rng = words(text), np.random.default_rng(0)
    clean = hear(x, sr)
    noisy = [wer(ref, words(hear(x + rng.normal(0, 10 ** ((-20 - snr) / 20), len(x)).astype(np.float32), sr)))
             for snr in (15, 10, 5)]
    return key, (wer(ref, words(clean)), float(np.mean(noisy)), k), x, sr, clean, speed


def main():
    tts_dir, asr_dir, *only = sys.argv[1:]
    OUT.mkdir(exist_ok=True)
    lines = [l for l in LINES if not only or l[0] in only]
    jobs = [(l, k, v) for l in lines for k, v in enumerate(SPEEDS_SLOW if l[0] in SLOW else SPEEDS.get(l[1], SPEEDS_OTHER))]
    jobs.sort(key=lambda j: -len(j[0][2]))
    best = {}
    with ProcessPoolExecutor(4, initializer=init, initargs=(tts_dir, asr_dir)) as pool:
        for r in pool.map(take, jobs):
            if r[0] not in best or r[1] < best[r[0]][1]:
                best[r[0]] = r
    total = 0
    for key, who, text in lines:
        _, (w, noisy, _), x, sr, clean, speed = best[key]
        sf.write(OUT / f"{key}.flac", x, sr, subtype="PCM_16")
        total += len(x) / sr
        print(f"{key:6} {who:9} {len(x) / sr:5.2f}s x{speed} sai {w:.0%}, khi ồn {noisy:.0%}" + (f" | {clean}" if w else ""))
    print(f"Tổng {total:.1f}s")


if __name__ == "__main__":
    main()
