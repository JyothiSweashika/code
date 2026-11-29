"""Profile picture (1080x1080) matching the bouncing-ball video style.
Designed to look good when Instagram/YouTube crop it to a circle."""
import colorsys, math, sys
from PIL import Image, ImageDraw, ImageFilter

S = 1080
out = sys.argv[1] if len(sys.argv) > 1 else "profile_picture.png"
BIG = S * 2  # draw at 2x then downscale for smooth edges
c = BIG / 2

def rgb(h, s=0.85, v=1.0):
    return tuple(int(x * 255) for x in colorsys.hsv_to_rgb(h % 1, s, v))

img = Image.new("RGB", (BIG, BIG), (12, 12, 18))
d = ImageDraw.Draw(img)

# spiral of growing rainbow ring outlines (the "trail")
R = BIG * 0.36
for i in range(140):
    t = i / 140
    r = 40 + 330 * t
    ang = i * 0.55
    dist = (R - r) * 0.92
    x, y = c + math.cos(ang) * dist, c + math.sin(ang) * dist
    d.ellipse([x - r, y - r, x + r, y + r], outline=rgb(0.55 + t * 0.9), width=6)

# glow behind the main ball
glow = Image.new("RGB", (BIG, BIG), (0, 0, 0))
gd = ImageDraw.Draw(glow)
br = BIG * 0.15
gd.ellipse([c - br * 1.5, c - br * 1.5, c + br * 1.5, c + br * 1.5], fill=(80, 170, 255))
glow = glow.filter(ImageFilter.GaussianBlur(90))
img = Image.blend(img, Image.composite(glow, img, glow.convert("L")), 0.6)
d = ImageDraw.Draw(img)

# outer boundary ring + central ball
d.ellipse([c - R - 14, c - R - 14, c + R + 14, c + R + 14], outline=(245, 245, 255), width=16)
d.ellipse([c - br, c - br, c + br, c + br], fill=(80, 175, 255), outline=(255, 255, 255), width=14)
# little shine highlight
d.ellipse([c - br * 0.55, c - br * 0.6, c - br * 0.15, c - br * 0.25], fill=(200, 230, 255))

img.resize((S, S), Image.LANCZOS).save(out)
print("saved", out)
