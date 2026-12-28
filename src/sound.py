"""Nhạc nền tự soạn, trộn với giọng đọc -> m.wav. Nhạc tự nhỏ lại khi có tiếng nói."""
import re
import subprocess

import numpy as np

from timeline import END, SAY, SR, clip

BEAT = 0.5
LOUDNESS = -14          # LUFS, mức các ứng dụng mạng xã hội thường dùng
MUSIC, DUCKED = -8, -19  # dB so với giọng: lúc không nói, lúc đang nói


def music(seconds):
    n = int(SR * seconds)
    out, rng = np.zeros(n + SR * 2), np.random.default_rng(1)

    def add(t, x, g):
        i = int(t * SR)
        x = x[: max(0, len(out) - i)]
        out[i : i + len(x)] += g * x

    T = lambda d: np.arange(int(SR * d)) / SR
    freq = lambda m: 440 * 2 ** ((m - 69) / 12)

    def pluck(m, d=0.5):
        t = T(d)
        tone = sum(np.sin(2 * np.pi * freq(m) * k * t) * np.exp(-t * (5 + 3 * k)) / k for k in (1, 2, 3, 4))
        return tone * np.minimum(1, t / 0.004) * np.minimum(1, (d - t) / 0.02)

    t = T(0.25)
    kick = np.sin(2 * np.pi * (50 * t + 9 * (1 - np.exp(-t * 22)))) * np.exp(-t * 14)
    t = T(0.16)
    clap = np.diff(rng.standard_normal(len(t)), prepend=0) * np.exp(-t * 30)
    t = T(0.05)
    hat = np.diff(rng.standard_normal(len(t)), n=2, prepend=[0, 0]) * np.exp(-t * 90)
    chords = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [60, 64, 69]), (41, [60, 65, 69])]
    tune = [[76, 0, 79, 76, 0, 74, 72, 0], [74, 0, 79, 74, 0, 71, 74, 0],
            [76, 0, 81, 79, 0, 76, 72, 0], [77, 0, 76, 74, 0, 72, 74, 79]]
    bars = int(np.ceil(seconds / (4 * BEAT)))
    for bar in range(bars):
        t0, last = bar * 4 * BEAT, bar == bars - 1
        root, notes = chords[0 if last else bar % 4]
        for q in range(4):
            add(t0 + q * BEAT, kick, 0.55)
            if q % 2:
                add(t0 + q * BEAT, clap, 0.1)
            add(t0 + (q + 0.5) * BEAT, hat, 0.035)
            for m in notes:
                add(t0 + (q + 0.5) * BEAT, pluck(m, 0.3), 0.07)
            add(t0 + q * BEAT, pluck(root, 0.45), 0.26)
        if 0 < bar and not last:
            for i, m in enumerate(tune[bar % 4]):
                if m:
                    add(t0 + i * BEAT / 2, pluck(m), 0.15)
    x = np.tanh(out[:n] * 1.1)
    x[-SR:] *= np.linspace(1, 0, SR)
    return x


def main():
    n = int(SR * END)
    voice, busy = np.zeros(n), np.zeros(n)
    for key, t in SAY.items():
        x, i = clip(key), int(t * SR)
        voice[i : i + len(x)] += x
        busy[max(0, i - SR // 5) : i + len(x) + SR // 2] = 1  # nhỏ nhạc trước và giữ sau câu nói
    w = int(0.25 * SR)
    busy = np.convolve(np.pad(busy, w // 2, mode="edge"), np.ones(w) / w, "same")[w // 2 : w // 2 + n]
    bed = music(END)
    bed *= np.sqrt((voice[voice != 0] ** 2).mean() / (bed ** 2).mean())
    mix = voice + bed * 10 ** ((MUSIC + (DUCKED - MUSIC) * busy) / 20)

    ff = ["ffmpeg", "-hide_banner", "-nostats", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-"]
    raw = mix.astype(np.float32).tobytes()
    log = subprocess.run(ff + ["-af", "ebur128", "-f", "null", "-"], input=raw, capture_output=True, check=True).stderr.decode()
    gain = LOUDNESS - float(re.findall(r"I:\s+(-[\d.]+) LUFS", log)[-1])
    subprocess.run(ff + ["-v", "error", "-af", f"volume={gain:.2f}dB,alimiter=limit=0.8:level=false", "-ar", str(SR), "m.wav"],
                   input=raw, check=True)


if __name__ == "__main__":
    main()
