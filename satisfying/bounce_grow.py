"""
Satisfying "growing ball in a circle" short-video generator.

Every time the ball hits the wall it grows, changes colour, leaves a trail
and plays a rising musical note. The video ends when the ball fills the circle.

Usage:
    python3 bounce_grow.py                 # default video
    python3 bounce_grow.py --seed 7 --growth 5 --out my_video.mp4

Needs: python3, numpy, pillow, ffmpeg.
"""
import argparse, colorsys, math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

p = argparse.ArgumentParser()
p.add_argument("--out", default="bounce_grow.mp4")
p.add_argument("--seed", type=int, default=3)
p.add_argument("--growth", type=float, default=6.0, help="px the ball grows per bounce")
p.add_argument("--title", default="Will it fill the circle?")
p.add_argument("--max-seconds", type=float, default=58)
a = p.parse_args()

W, H, FPS, SUB, SR = 1080, 1920, 60, 8, 44100
CX, CY, R = W / 2, H / 2 + 60, 470
rng = np.random.default_rng(a.seed)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f_title, f_count = ImageFont.truetype(FONT, 72), ImageFont.truetype(FONT, 110)

# physics state (pixels, seconds)
r = 22.0
x, y = CX + rng.uniform(-150, 150), CY - 200
vx, vy = rng.uniform(-500, 500), 0.0
G, MIN_SPEED = 1500.0, 900.0
hue, bounces = rng.random(), 0
SCALE = [0, 2, 4, 7, 9]  # major pentatonic -> always sounds nice
events = []  # (time, frequency)

def rgb(h, s=0.85, v=1.0):
    return tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h % 1, s, v))

trail = Image.new("RGB", (W, H), (12, 12, 18))
td = ImageDraw.Draw(trail)
td.ellipse([CX - R - 6, CY - R - 6, CX + R + 6, CY + R + 6], outline=(240, 240, 255), width=6)

os.makedirs("frames_tmp", exist_ok=True)
ff = subprocess.Popen(
    ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
     "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
     "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "video_only.mp4"],
    stdin=subprocess.PIPE)

flash, frame, done_at = 0.0, 0, None
dt = 1 / FPS / SUB
while True:
    t = frame / FPS
    if done_at is None:
        for _ in range(SUB):
            vy += G * dt
            x += vx * dt; y += vy * dt
            dx, dy = x - CX, y - CY
            d = math.hypot(dx, dy)
            if d + r >= R:
                nx, ny = dx / d, dy / d
                dot = vx * nx + vy * ny
                if dot > 0:  # moving outward -> bounce
                    vx -= 2 * dot * nx; vy -= 2 * dot * ny
                    sp = math.hypot(vx, vy)
                    if sp < MIN_SPEED:
                        vx, vy = vx / sp * MIN_SPEED, vy / sp * MIN_SPEED
                    r = min(R, r + a.growth)
                    bounces += 1; hue += 0.037; flash = 1.0
                    n = SCALE[bounces % 5] + 12 * (bounces // 5 % 3)
                    events.append((t, 261.63 * 2 ** (n / 12)))
                x, y = CX + nx * max(0, R - r), CY + ny * max(0, R - r)
            if r >= R - 1:
                done_at = t
                events.append((t, 130.81)); events.append((t, 196.0)); events.append((t, 523.25))
                break
        td.ellipse([x - r, y - r, x + r, y + r], outline=rgb(hue), width=3)

    img = trail.copy()
    dr = ImageDraw.Draw(img)
    dr.ellipse([x - r, y - r, x + r, y + r], fill=rgb(hue, 0.7, 1.0), outline=(255, 255, 255), width=5)
    if flash > 0:  # glowing ring on impact
        g = int(240 * flash)
        dr.ellipse([CX - R - 14, CY - R - 14, CX + R + 14, CY + R + 14],
                   outline=(g, g, int(g * 1.05) if g < 243 else 255), width=4)
        flash = max(0, flash - 0.08)
    dr.text((W / 2, 230), a.title, font=f_title, fill=(255, 255, 255), anchor="mm")
    dr.text((W / 2, CY + R + 190), str(bounces), font=f_count, fill=rgb(hue), anchor="mm")
    if done_at is not None:
        k = min(1, (t - done_at) / 0.6)
        dr.text((W / 2, CY), "FULL!", font=f_count, fill=(int(20 * k),) * 3, anchor="mm")
    ff.stdin.write(img.tobytes())
    frame += 1
    if (done_at is not None and t - done_at > 2.5) or t > a.max_seconds:
        break
ff.stdin.close(); ff.wait()
duration = frame / FPS

# ---- audio: soft bell/marimba tone per bounce ----
audio = np.zeros(int(SR * (duration + 1)))
for (t0, f) in events:
    n = int(SR * 1.2)
    tt = np.arange(n) / SR
    tone = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(4 * np.pi * f * tt)
            + 0.12 * np.sin(6 * np.pi * f * tt)) * np.exp(-tt * 5) * np.minimum(1, tt * 400)
    s = int(t0 * SR); audio[s:s + n] += tone[: len(audio) - s] * 0.3
audio = audio[: int(SR * duration)]
audio /= max(1e-9, np.abs(audio).max()) / 0.9
with wave.open("audio.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((audio * 32767).astype(np.int16).tobytes())

subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "video_only.mp4", "-i", "audio.wav",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", a.out], check=True)
for fn in ("video_only.mp4", "audio.wav"):
    os.remove(fn)
os.rmdir("frames_tmp")
print(f"done: {a.out}  {duration:.1f}s  {bounces} bounces")
