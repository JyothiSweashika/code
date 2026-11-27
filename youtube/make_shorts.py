"""Render vertical (1080x1920) text-driven YouTube Shorts for Sweashika Updates.

Usage:  python3 make_shorts.py            # renders every short in shorts.json
        python3 make_shorts.py s03        # renders one short by id

Needs: Pillow with raqm (for Telugu shaping), ffmpeg, Noto Sans + Noto Sans Telugu fonts.
"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = Path(__file__).parent
OUT = HERE / "videos"
FONT_DIR = Path("/usr/share/fonts/truetype/noto")
LATIN_BOLD = str(FONT_DIR / "NotoSans-Bold.ttf")
TELUGU_BOLD = str(FONT_DIR / "NotoSansTelugu-Bold.ttf")
CHANNEL = "SWEASHIKA UPDATES"

_font_cache = {}


def font(path, size):
    key = (path, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
    return _font_cache[key]


def is_latin_letter(ch):
    return ch.isascii() and ch.isalpha()


def runs(word, lang):
    """Split a word into (text, font_path) runs so Latin letters use the Latin font."""
    base = TELUGU_BOLD if lang == "te" else LATIN_BOLD
    out = []
    for ch in word:
        fp = LATIN_BOLD if is_latin_letter(ch) else (TELUGU_BOLD if "ఀ" <= ch <= "౿" else base)
        if out and out[-1][1] == fp:
            out[-1][0] += ch
        else:
            out.append([ch, fp])
    return out


def word_width(word, lang, size):
    return sum(font(fp, size).getlength(t) for t, fp in runs(word, lang))


def wrap(text, lang, size, max_w):
    lines = []
    for para in text.split("\n"):
        cur = []
        for w in para.split():
            trial = cur + [w]
            if cur and word_width(" ".join(trial), lang, size) > max_w:
                lines.append(" ".join(cur))
                cur = [w]
            else:
                cur = trial
        lines.append(" ".join(cur))
    return lines


def draw_line(draw, x, y, line, lang, size, fill):
    for t, fp in runs(line, lang):
        f = font(fp, size)
        draw.text((x, y), t, font=f, fill=fill)
        x += f.getlength(t)


def text_layer(text, lang, size, color, box_color=None, max_w=920):
    """Return an RGBA layer (W x H) with centered, wrapped text."""
    lines = wrap(text, lang, size, max_w)
    while len(lines) > 7 and size > 48:
        size -= 6
        lines = wrap(text, lang, size, max_w)
    line_h = int(size * (1.55 if lang == "te" else 1.3))
    block_h = line_h * len(lines)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    y0 = (H - block_h) // 2
    if box_color:
        widths = [word_width(l, lang, size) for l in lines]
        bw = max(widths) + 100
        d.rounded_rectangle([(W - bw) / 2, y0 - 50, (W + bw) / 2, y0 + block_h + 40], 48, fill=box_color)
    # soft shadow
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    for i, l in enumerate(lines):
        x = (W - word_width(l, lang, size)) / 2
        draw_line(sd, x + 4, y0 + i * line_h + 6, l, lang, size, (0, 0, 0, 160))
    layer = Image.alpha_composite(layer, shadow.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(layer)
    for i, l in enumerate(lines):
        x = (W - word_width(l, lang, size)) / 2
        draw_line(d, x, y0 + i * line_h, l, lang, size, color)
    return layer


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def background(c1, c2, tag, lang):
    a, b = hex_rgb(c1), hex_rgb(c2)
    grad = Image.new("RGB", (1, H))
    for y in range(H):
        t = y / (H - 1)
        grad.putpixel((0, y), tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)))
    img = grad.resize((W, H)).convert("RGBA")
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-300, -200, 700, 800], fill=(255, 255, 255, 40))
    gd.ellipse([500, 1300, 1500, 2300], fill=(255, 255, 255, 30))
    img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(120)))
    d = ImageDraw.Draw(img)
    f = font(LATIN_BOLD, 40)
    d.text(((W - f.getlength(CHANNEL)) / 2, 150), CHANNEL, font=f, fill=(255, 255, 255, 230))
    d.rounded_rectangle([W / 2 - 60, 215, W / 2 + 60, 223], 4, fill=(255, 214, 10, 255))
    pill = tag.upper() if lang == "en" else tag
    tw = word_width(pill, lang, 38)
    d.rounded_rectangle([(W - tw) / 2 - 30, 260, (W + tw) / 2 + 30, 330], 35, fill=(0, 0, 0, 90))
    draw_line(d, (W - tw) / 2, 268 if lang == "en" else 262, pill, lang, 38, (255, 214, 10, 255))
    return img


def slide_duration(text, lang):
    per_char = 0.06 if lang == "en" else 0.07
    return max(2.2, min(5.0, 0.9 + per_char * len(text)))


def render(short):
    lang = short["lang"]
    bg = background(short["colors"][0], short["colors"][1], short["tag"], lang)
    slides = [("hook", short["hook"])] + [("body", s) for s in short["slides"]] + [("end", short["end"])]
    layers = []
    for kind, text in slides:
        if kind == "hook":
            layers.append((text_layer(text, lang, 104, (255, 255, 255, 255), (0, 0, 0, 70)), 2.6))
        elif kind == "end":
            layers.append((text_layer(text, lang, 78, (20, 20, 20, 255), (255, 214, 10, 240)), 2.8))
        else:
            layers.append((text_layer(text, lang, 80, (255, 255, 255, 255)), slide_duration(text, lang)))
    total = sum(d for _, d in layers)
    n_frames = int(total * FPS)
    OUT.mkdir(exist_ok=True)
    out = OUT / f"{short['id']}_{short['slug']}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
           "-shortest", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    frame = 0
    t_start = 0.0
    for layer, dur in layers:
        f_count = int(round(dur * FPS))
        for i in range(f_count):
            t = i / FPS
            fade = min(1.0, t / 0.35)
            ease = 1 - (1 - fade) ** 3
            offset = int((1 - ease) * 60)
            img = bg.copy()
            lay = layer if ease >= 1 else Image.eval(layer.getchannel("A"), lambda a, e=ease: int(a * e))
            if ease < 1:
                l2 = layer.copy()
                l2.putalpha(lay)
                lay = l2
            img.alpha_composite(lay, (0, offset))
            # progress bar
            d = ImageDraw.Draw(img)
            p = min(1.0, (frame + 1) / n_frames)
            d.rectangle([0, H - 18, int(W * p), H], fill=(255, 214, 10, 255))
            proc.stdin.write(img.convert("RGB").tobytes())
            frame += 1
        t_start += dur
    proc.stdin.close()
    proc.wait()
    print(f"{out.name}: {total:.1f}s")


def main():
    shorts = json.loads((HERE / "shorts.json").read_text(encoding="utf-8"))
    want = set(sys.argv[1:])
    for s in shorts:
        if not want or s["id"] in want:
            render(s)


if __name__ == "__main__":
    main()
