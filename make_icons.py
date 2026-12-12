"""Generate PWA icons for the 운동 기록 app (no network needed).

Draws a bold barbell mark on the app's dark background (#0e1015) with the
app accent blue (#4f8cff). Content stays inside the maskable safe zone.
"""
from PIL import Image, ImageDraw

S = 512
SS = 4  # supersample factor
W = S * SS

BG_TOP = (14, 16, 21)      # --bg  #0e1015
BG_BOT = (30, 36, 52)      # slightly lifted for depth
ACCENT = (79, 140, 255)    # --accent #4f8cff
ACCENT_LIGHT = (150, 190, 255)
BAR = (232, 238, 252)


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def rr(draw, box, radius, fill):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle([x0, y0, x1, y1], radius=radius, fill=fill)


def make() -> Image.Image:
    img = Image.new("RGB", (W, W), BG_TOP)
    d = ImageDraw.Draw(img)

    # vertical gradient background
    for y in range(W):
        d.line([(0, y), (W, y)], fill=lerp(BG_TOP, BG_BOT, y / (W - 1)))

    cx, cy = W / 2, W / 2
    k = SS  # scale helper

    # ---- barbell ----
    # bar
    bar_h = 24 * k
    bar_w = 320 * k
    rr(d, [cx - bar_w / 2, cy - bar_h / 2, cx + bar_w / 2, cy + bar_h / 2],
       radius=bar_h / 2, fill=BAR)

    # plates: (offset from center, width, height, color)
    plates = [
        (104, 40, 200, ACCENT),          # outer plate
        (150, 34, 132, ACCENT_LIGHT),    # inner plate
    ]
    for off, w, h, col in plates:
        w, h, off = w * k, h * k, off * k
        for sign in (-1, 1):
            x0 = cx + sign * off - (w / 2 if sign > 0 else -w / 2) * 0
            # left plate spans [cx-off-w/2, cx-off+w/2]
            x0 = cx + sign * off - w / 2
            x1 = x0 + w
            rr(d, [x0, cy - h / 2, x1, cy + h / 2], radius=w / 2.6, fill=col)

    # subtle grip notches on the bar
    for gx in (-46, -16, 16, 46):
        notch_w = 7 * k
        notch_h = bar_h * 0.45
        x = cx + gx * k
        rr(d, [x - notch_w / 2, cy - notch_h / 2, x + notch_w / 2, cy + notch_h / 2],
           radius=notch_w / 2, fill=(120, 150, 200))

    return img.resize((S, S), Image.LANCZOS)


if __name__ == "__main__":
    icon = make()
    icon.save("icon-512.png", optimize=True)
    icon.resize((192, 192), Image.LANCZOS).save("icon-192.png", optimize=True)
    print("wrote icon-512.png, icon-192.png")
