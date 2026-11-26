"""Render entry.png (1024x1024) for news-image-20261126.

Draws a one-page broadsheet of Thursday 26 November 2026 from the
verified story data in stories.py.  All scenes are original flat
illustrations drawn with PIL primitives; no photographs are used.
Run locally with:  python3 draw.py   (writes ./entry.png)
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

import stories

W = H = 1024
BG = (247, 242, 231)
INK = (26, 26, 26)
NAVY = (16, 42, 74)
RED = (176, 32, 44)
GOLD = (198, 150, 44)
CARD = (255, 255, 255)
BORDER = (206, 196, 172)
MUTED = (96, 90, 78)

FONT_DIR = "/usr/share/fonts/truetype"
SERIF_B = os.path.join(FONT_DIR, "noto/NotoSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "noto/NotoSerif-Regular.ttf")
SERIF_I = os.path.join(FONT_DIR, "noto/NotoSerif-Italic.ttf")
SANS = os.path.join(FONT_DIR, "noto/NotoSans-Regular.ttf")
SANS_B = os.path.join(FONT_DIR, "noto/NotoSans-Bold.ttf")
SANS_I = os.path.join(FONT_DIR, "noto/NotoSans-Italic.ttf")

STATUS_FILL = {
    "CONFIRMED": (30, 120, 70),
    "OFFICIAL": (16, 42, 74),
    "REPORTED": (166, 110, 16),
    "CLAIM": (176, 32, 44),
    "ONGOING": (110, 62, 160),
}


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, maxw):
    """Greedy word wrap; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_font(d, text, path, maxw, start, floor=10):
    size = start
    while size > floor:
        f = fnt(path, size)
        if d.textlength(text, font=f) <= maxw:
            return f
        size -= 2
    return fnt(path, floor)


def text(d, xy, s, font, fill=INK, anchor="la"):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)


def centre(d, cx, y, s, font, fill=INK):
    d.text((cx, y), s, font=font, fill=fill, anchor="ma")


# ---------------------------------------------------------------- scenes
# Each scene paints inside the box (x, y, w, h).  Original flat drawings.

def scene_parade(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 38, 66))
    # skyline
    for bx, bw, bh in [(0.02, 0.10, 0.55), (0.14, 0.08, 0.42), (0.80, 0.09, 0.5),
                       (0.90, 0.08, 0.62), (0.70, 0.07, 0.36)]:
        d.rectangle([x + bx * w, y + h - bh * h, x + (bx + bw) * w, y + h],
                    fill=(13, 22, 40))
        for wy in range(3):
            d.rectangle([x + (bx + 0.02) * w, y + h - bh * h + 6 + wy * 12,
                         x + (bx + 0.05) * w, y + h - bh * h + 11 + wy * 12],
                        fill=(240, 200, 90))
    # rain
    for i in range(26):
        rx = x + (i * 37) % int(w)
        ry = y + (i * 23) % int(h * 0.7)
        d.line([rx, ry, rx - 5, ry + 11], fill=(150, 180, 220), width=1)
    # balloon: big oval, basket, ropes
    cx, cy = x + w * 0.47, y + h * 0.34
    rw, rh = w * 0.20, h * 0.30
    d.ellipse([cx - rw, cy - rh, cx + rw, cy + rh], fill=(214, 69, 65))
    d.ellipse([cx - rw * 0.45, cy - rh, cx + rw * 0.1, cy + rh],
              fill=(226, 92, 84))
    d.polygon([(cx - rw * 0.5, cy + rh * 0.8), (cx + rw * 0.5, cy + rh * 0.8),
               (cx + 8, cy + rh + 16), (cx - 8, cy + rh + 16)], outline=(220, 220, 220))
    d.rectangle([cx - 9, cy + rh + 15, cx + 9, cy + rh + 27], fill=(150, 105, 60))
    # wind streaks
    for i, wy in enumerate([0.16, 0.24, 0.60]):
        sx = x + w * (0.60 + 0.05 * i)
        d.line([sx, y + h * wy, sx + w * 0.22, y + h * wy], fill=(200, 220, 245), width=2)
    if h > 80:
        d.rectangle([x, y + h - 20, x + w, y + h], fill=RED)
        centre(d, x + w / 2, y + h - 17, "POSTPONED TO SATURDAY",
               fnt(SANS_B, 12), fill=(255, 255, 255))


def scene_eu(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 44, 110))
    cx, cy, r = x + w * 0.5, y + h * 0.42, min(w, h) * 0.30
    for i in range(12):
        a = 2 * math.pi * i / 12 - math.pi / 2
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.polygon([(sx, sy - 5), (sx + 1.8, sy - 1.2), (sx + 4.8, sy - 1.2),
                   (sx + 2.4, sy + 1.2), (sx + 3.2, sy + 4.6), (sx, sy + 2.4),
                   (sx - 3.2, sy + 4.6), (sx - 2.4, sy + 1.2), (sx - 4.8, sy - 1.2),
                   (sx - 1.8, sy - 1.2)], fill=GOLD)
    # building silhouette
    by = y + h * 0.78
    d.rectangle([x + w * 0.18, by, x + w * 0.82, y + h], fill=(235, 238, 245))
    d.rectangle([x + w * 0.14, by - 6, x + w * 0.86, by], fill=(200, 205, 218))
    for i in range(6):
        d.rectangle([x + w * (0.24 + i * 0.09), by + 6, x + w * (0.29 + i * 0.09),
                     y + h - 4], fill=(96, 122, 168))


def scene_candle(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(46, 26, 30))
    # open book
    bx, by = x + w * 0.10, y + h * 0.34
    bw, bh = w * 0.42, h * 0.44
    d.polygon([(bx, by), (bx + bw / 2, by - 8), (bx + bw / 2, by + bh),
               (bx, by + bh - 6)], fill=(240, 234, 214))
    d.polygon([(bx + bw, by), (bx + bw / 2, by - 8), (bx + bw / 2, by + bh),
               (bx + bw, by + bh - 6)], fill=(226, 218, 192))
    for i in range(3):
        d.line([bx + 8, by + 10 + i * 11, bx + bw / 2 - 8, by + 8 + i * 11],
               fill=(118, 108, 90))
        d.line([bx + bw / 2 + 8, by + 8 + i * 11, bx + bw - 8, by + 10 + i * 11],
               fill=(118, 108, 90))
    # candle
    cx = x + w * 0.74
    d.rectangle([cx - 13, y + h * 0.42, cx + 13, y + h * 0.86], fill=(238, 232, 218))
    d.ellipse([cx - 13, y + h * 0.38, cx + 13, y + h * 0.46], fill=(250, 246, 232))
    fx, fy = cx, y + h * 0.30
    d.ellipse([fx - 6, fy - 14, fx + 6, fy + 6], fill=(245, 166, 35))
    d.ellipse([fx - 2.5, fy - 8, fx + 2.5, fy + 4], fill=(255, 226, 130))
    # tricolour strip
    sh = 6
    d.rectangle([x, y + h - sh * 3, x + w, y + h - sh * 2], fill=(240, 140, 50))
    d.rectangle([x, y + h - sh * 2, x + w, y + h - sh], fill=(245, 245, 240))
    d.rectangle([x, y + h - sh, x + w, y + h], fill=(40, 140, 70))


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 52, 66))
    d.rectangle([x, y + h * 0.45, x + w, y + h], fill=(46, 36, 44))
    for bx, bw, bh in [(0.04, 0.16, 0.4), (0.24, 0.12, 0.3), (0.62, 0.14, 0.36),
                       (0.80, 0.16, 0.44)]:
        d.rectangle([x + bx * w, y + h - bh * h, x + (bx + bw) * w, y + h],
                    fill=(24, 20, 26))
    # burst
    cx, cy = x + w * 0.46, y + h * 0.36
    for i in range(8):
        a = 2 * math.pi * i / 8
        d.line([cx, cy, cx + 20 * math.cos(a), cy + 20 * math.sin(a)],
               fill=(255, 170, 60), width=3)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 200, 90))
    for i, (ox, oy, r) in enumerate([(0.30, 0.16, 12), (0.38, 0.10, 8), (0.56, 0.14, 10)]):
        d.ellipse([x + ox * w - r, y + oy * h - r, x + ox * w + r, y + oy * h + r],
                  fill=(120, 110, 115))


def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.55], fill=(168, 205, 228))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(38, 92, 140))
    hx, hy = x + w * 0.16, y + h * 0.52
    d.polygon([(hx, hy), (hx + w * 0.62, hy), (hx + w * 0.55, hy + h * 0.14),
               (hx + w * 0.06, hy + h * 0.14)], fill=(60, 60, 66))
    d.rectangle([hx + w * 0.08, hy - h * 0.16, hx + w * 0.2, hy], fill=(230, 230, 230))
    d.rectangle([hx + w * 0.24, hy - h * 0.07, hx + w * 0.55, hy], fill=(178, 60, 50))
    # naval mine
    mx, my = x + w * 0.86, y + h * 0.74
    d.ellipse([mx - 10, my - 10, mx + 10, my + 10], fill=(30, 30, 34))
    for i in range(8):
        a = 2 * math.pi * i / 8
        d.line([mx, my, mx + 15 * math.cos(a), my + 15 * math.sin(a)],
               fill=(30, 30, 34), width=2)
    for i in range(5):
        wx = x + (i * 53) % int(w)
        d.arc([wx, y + h * 0.80, wx + 26, y + h * 0.92], 180, 360,
              fill=(170, 215, 240), width=2)


def scene_refinery(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 206, 160))
    d.rectangle([x, y + h * 0.8, x + w, y + h], fill=(150, 118, 84))
    for tx, th in [(0.12, 0.52), (0.30, 0.66), (0.52, 0.44)]:
        d.rectangle([x + tx * w, y + h - th * h, x + (tx + 0.07) * w, y + h * 0.82],
                    fill=(110, 104, 98))
        d.rectangle([x + tx * w, y + h - th * h, x + (tx + 0.07) * w,
                     y + h - th * h + 7], fill=(178, 60, 50))
    d.line([x + w * 0.19, y + h * 0.45, x + w * 0.62, y + h * 0.45],
           fill=(110, 104, 98), width=4)
    d.ellipse([x + w * 0.62, y + h * 0.42, x + w * 0.80, y + h * 0.62],
              fill=(140, 132, 124))
    # drone silhouette
    dx, dy = x + w * 0.80, y + h * 0.18
    d.rectangle([dx - 12, dy - 3, dx + 12, dy + 3], fill=(40, 40, 44))
    for ox, oy in [(-16, -8), (16, -8), (-16, 8), (16, 8)]:
        d.ellipse([dx + ox - 5, dy + oy - 2, dx + ox + 5, dy + oy + 2],
                  outline=(40, 40, 44), width=2)
    d.polygon([(x + w * 0.30, y + h * 0.30), (x + w * 0.335, y + h * 0.16),
               (x + w * 0.37, y + h * 0.30)], fill=(230, 90, 50))


def scene_drone(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 26, 48))
    dx, dy = x + w * 0.30, y + h * 0.34
    d.rectangle([dx - 13, dy - 4, dx + 13, dy + 4], fill=(200, 205, 215))
    for ox, oy in [(-19, -10), (19, -10), (-19, 10), (19, 10)]:
        d.ellipse([dx + ox - 6, dy + oy - 2.5, dx + ox + 6, dy + oy + 2.5],
                  outline=(200, 205, 215), width=2)
    for i in range(4):
        sx = x + w * (0.55 + i * 0.10)
        d.line([sx, y + h * 0.10, sx - 8, y + h * 0.30], fill=(255, 170, 60), width=2)
        d.polygon([(sx - 11, y + h * 0.30), (sx - 5, y + h * 0.30),
                   (sx - 8, y + h * 0.38)], fill=(255, 120, 50))
    # shield arc
    d.arc([x + w * 0.52, y + h * 0.34, x + w * 0.94, y + h * 0.95], 180, 330,
          fill=(90, 200, 130), width=3)
    if h > 90:
        d.rectangle([x + w * 0.60, y + h - 22, x + w * 0.97, y + h - 4],
                    fill=(12, 18, 34))
        centre(d, x + w * 0.785, y + h - 20, "88 OF 112 DOWNED",
               fnt(SANS_B, 11), fill=(140, 230, 170))


def scene_chess(d, x, y, w, h):
    sq = h / 4.0
    ox = x + w * 0.06
    cols = 6 if h > 60 else 11
    for r in range(4):
        for c in range(cols):
            fill = (238, 232, 210) if (r + c) % 2 == 0 else (70, 90, 70)
            d.rectangle([ox + c * sq, y + r * sq, ox + (c + 1) * sq,
                         y + (r + 1) * sq], fill=fill)
    if h <= 60:
        # two simple piece silhouettes on the small board
        for px, col in [(0.30, (30, 30, 34)), (0.68, (240, 238, 230))]:
            bx = x + w * px
            d.polygon([(bx - 6, y + h), (bx + 6, y + h), (bx + 3, y + h * 0.52),
                       (bx - 3, y + h * 0.52)], fill=col)
            d.ellipse([bx - 4, y + h * 0.34, bx + 4, y + h * 0.52], fill=col)
        return
    # two clocks
    for i, cx in enumerate([0.58, 0.80]):
        bx = x + w * cx
        d.rounded_rectangle([bx, y + h * 0.22, bx + w * 0.17, y + h * 0.52],
                            4, fill=(30, 30, 34))
        centre(d, bx + w * 0.085, y + h * 0.28, "1:32", fnt(SANS_B, 13),
               fill=(255, 220, 120))
    if h > 90:
        d.rectangle([x + w * 0.55, y + h - 22, x + w * 0.97, y + h - 4],
                    fill=(30, 30, 34))
        centre(d, x + w * 0.76, y + h - 20, "SCORE 1 - 1",
               fnt(SANS_B, 11), fill=(255, 255, 255))


def scene_factory(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 235))
    d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(120, 118, 110))
    d.rectangle([x + w * 0.08, y + h * 0.42, x + w * 0.55, y + h * 0.82],
                fill=(150, 96, 74))
    for tx in [0.16, 0.30]:
        d.rectangle([x + tx * w, y + h * 0.16, x + (tx + 0.07) * w, y + h * 0.42],
                    fill=(110, 100, 94))
        d.ellipse([x + tx * w - 3, y + h * 0.06, x + tx * w + 12, y + h * 0.17],
                  fill=(235, 240, 244))
    for i in range(4):
        d.rectangle([x + w * (0.12 + i * 0.10), y + h * 0.52,
                     x + w * (0.18 + i * 0.10), y + h * 0.64],
                    fill=(250, 214, 120))
    # big green arrow
    ax, ay = x + w * 0.66, y + h * 0.62
    d.line([ax, ay, ax + w * 0.20, ay - h * 0.34], fill=(30, 150, 80), width=6)
    d.polygon([(ax + w * 0.20, ay - h * 0.40), (ax + w * 0.145, ay - h * 0.30),
               (ax + w * 0.235, ay - h * 0.255)], fill=(30, 150, 80))
    if h > 60:
        centre(d, x + w * 0.76, y + h * 0.66, "+36%", fnt(SANS_B, 15),
               fill=(22, 120, 66))


def scene_islands(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.6], fill=(170, 214, 235))
    d.rectangle([x, y + h * 0.6, x + w, y + h], fill=(40, 120, 165))
    d.ellipse([x + w * 0.78, y + h * 0.08, x + w * 0.92, y + h * 0.30],
              fill=(250, 200, 70))
    for ix, iw in [(0.16, 0.30), (0.56, 0.24)]:
        d.polygon([(x + ix * w, y + h * 0.62), (x + (ix + iw * 0.5) * w, y + h * 0.44),
                   (x + (ix + iw) * w, y + h * 0.62)], fill=(64, 150, 90))
        px = x + (ix + iw * 0.5) * w
        d.line([px, y + h * 0.47, px, y + h * 0.34], fill=(110, 80, 50), width=3)
        for a in range(5):
            ang = math.pi * (0.15 + 0.175 * a)
            d.line([px, y + h * 0.34, px + 13 * math.cos(ang),
                    y + h * 0.34 - 10 * math.sin(ang)], fill=(40, 130, 70), width=2)
    if h > 60:
        d.rectangle([x + w * 0.04, y + h - 20, x + w * 0.44, y + h - 3],
                    fill=(16, 42, 74))
        centre(d, x + w * 0.24, y + h - 18, "AU$740m / 10 YEARS",
               fnt(SANS_B, 10), fill=(255, 255, 255))


def scene_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 250, 248))
    for i in range(4):
        gy = y + h * (0.2 + i * 0.2)
        d.line([x + 6, gy, x + w - 6, gy], fill=(215, 215, 210))
    pts = [(0.06, 0.72), (0.22, 0.62), (0.36, 0.68), (0.52, 0.48),
           (0.68, 0.52), (0.84, 0.30), (0.95, 0.20)]
    xy = [(x + px * w, y + py * h) for px, py in pts]
    d.line(xy, fill=(30, 150, 80), width=3)
    for px, py in pts[::2]:
        d.rectangle([x + px * w - 3, y + (py - 0.07) * h, x + px * w + 3,
                     y + (py + 0.07) * h], outline=(30, 120, 70), width=2)
    d.polygon([(x + w * 0.95, y + h * 0.13), (x + w * 0.885, y + h * 0.235),
               (x + w * 0.985, y + h * 0.26)], fill=(30, 150, 80))


def scene_station(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(8, 12, 32))
    for i in range(24):
        sx = x + (i * 41) % int(w)
        sy = y + (i * 29) % int(h * 0.8)
        d.point((sx, sy), fill=(230, 235, 255))
    cx, cy = x + w * 0.5, y + h * 0.44
    d.rectangle([cx - w * 0.30, cy - 7, cx - w * 0.06, cy + 7], fill=(52, 92, 170))
    d.rectangle([cx + w * 0.06, cy - 7, cx + w * 0.30, cy + 7], fill=(52, 92, 170))
    for i in range(4):
        d.line([cx - w * (0.24 - i * 0.0) + i * 4, cy - 7, cx - w * 0.24 + i * 4,
                cy + 7], fill=(120, 160, 220))
    d.rectangle([cx - 9, cy - 11, cx + 26, cy + 11], fill=(225, 228, 235))
    d.rectangle([cx + 26, cy - 6, cx + 44, cy + 6], fill=(190, 195, 205))
    # earth arc + crescent flag hint
    d.ellipse([x + w * 0.1, y + h * 0.86, x + w * 0.9, y + h * 1.5],
              fill=(46, 100, 170))
    d.ellipse([cx + w * 0.30, cy - h * 0.26, cx + w * 0.30 + 13,
              cy - h * 0.26 + 13], outline=(240, 240, 240), width=2)


def scene_crates(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 220, 230))
    d.line([x + w * 0.06, y + h * 0.10, x + w * 0.94, y + h * 0.10],
           fill=(70, 70, 76), width=3)
    d.line([x + w * 0.5, y + h * 0.10, x + w * 0.5, y + h * 0.30],
           fill=(70, 70, 76), width=2)
    cols = [(176, 60, 50), (52, 92, 170), (40, 150, 90), (230, 160, 50)]
    cw, ch = w * 0.20, h * 0.24
    for row in range(2):
        for i in range(4):
            bx = x + w * 0.05 + i * (cw + 3)
            by = y + h * 0.86 - (row + 1) * (ch + 2)
            d.rectangle([bx, by, bx + cw, by + ch], fill=cols[(i + row) % 4])
            d.line([bx, by, bx + cw, by + ch], fill=(0, 0, 0), width=1)
    if h > 60:
        d.rectangle([x + w * 0.70, y + h * 0.16, x + w * 0.96, y + h * 0.40],
                    fill=RED)
        centre(d, x + w * 0.83, y + h * 0.185, "14", fnt(SERIF_B, 17),
               fill=(255, 255, 255))


SCENES = {
    "parade": scene_parade, "eu": scene_eu, "candle": scene_candle,
    "gaza": scene_gaza, "tanker": scene_tanker, "refinery": scene_refinery,
    "drone": scene_drone, "chess": scene_chess, "factory": scene_factory,
    "islands": scene_islands, "chart": scene_chart, "station": scene_station,
    "crates": scene_crates,
}

# ------------------------------------------------------------- world map
# Simplified continent polygons in (lon, lat), drawn as filled shapes.
LAND = [
    [(-168, 66), (-140, 70), (-125, 72), (-108, 73), (-95, 80), (-86, 70),
     (-80, 73), (-76, 62), (-65, 60), (-56, 52), (-60, 46), (-70, 44),
     (-74, 40), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-89, 29),
     (-94, 29), (-97, 26), (-97, 22), (-94, 17), (-87, 15), (-83, 9),
     (-79, 9), (-86, 13), (-92, 15), (-97, 16), (-105, 20), (-110, 23),
     (-114, 29), (-117, 33), (-122, 37), (-124, 46), (-130, 54), (-142, 60),
     (-155, 60), (-168, 66)],
    [(-45, 60), (-30, 68), (-22, 70), (-20, 76), (-30, 80), (-45, 80),
     (-55, 76), (-53, 68), (-45, 60)],
    [(-79, 9), (-75, 11), (-72, 12), (-64, 10), (-55, 6), (-50, 0),
     (-44, -3), (-35, -8), (-39, -13), (-40, -20), (-48, -26), (-52, -33),
     (-57, -38), (-62, -39), (-65, -41), (-65, -45), (-67, -50), (-68, -54),
     (-71, -54), (-73, -50), (-73, -44), (-73, -37), (-71, -30), (-70, -20),
     (-75, -15), (-79, -8), (-81, -4), (-80, 1), (-77, 4), (-79, 9)],
    [(-9, 43), (-9, 37), (-6, 36), (-2, 37), (0, 39), (3, 42), (7, 44),
     (10, 44), (12, 42), (16, 38), (20, 40), (23, 36), (27, 38), (30, 36),
     (36, 36), (36, 33), (34, 31), (39, 21), (43, 12), (45, 12), (52, 15),
     (55, 17), (59, 22), (57, 26), (52, 25), (50, 29), (54, 26), (58, 27),
     (61, 25), (66, 25), (72, 20), (73, 16), (72, 10), (76, 8), (80, 7),
     (84, 12), (88, 14), (90, 16), (92, 16), (95, 16), (98, 10), (100, 6),
     (103, 2), (106, 5), (108, 10), (110, 14), (108, 18), (106, 20),
     (108, 22), (110, 24), (114, 26), (118, 28), (120, 30), (122, 32),
     (124, 34), (121, 37), (120, 39), (122, 40), (124, 42), (127, 42),
     (130, 44), (132, 46), (135, 48), (138, 50), (141, 53), (141, 56),
     (138, 58), (141, 60), (146, 60), (152, 62), (158, 64), (164, 66),
     (170, 68), (176, 68), (178, 66), (178, 70), (168, 72), (155, 72),
     (142, 72), (130, 72), (118, 73), (108, 74), (98, 77), (88, 74),
     (78, 72), (68, 72), (58, 69), (50, 68), (44, 68), (38, 66), (34, 66),
     (33, 69), (28, 71), (22, 70), (17, 69), (13, 67), (11, 64), (6, 61),
     (5, 59), (7, 57), (10, 57), (13, 55), (18, 56), (21, 55), (24, 58),
     (24, 60), (21, 60), (19, 57), (17, 54), (15, 51), (14, 48), (16, 46),
     (13, 44), (8, 44), (3, 43), (-1, 44), (-2, 47), (-5, 48), (-2, 50),
     (1, 51), (4, 52), (7, 54), (8, 55), (5, 57), (2, 54), (-2, 53),
     (-4, 55), (-3, 57), (-6, 58), (-9, 55), (-10, 52), (-8, 50),
     (-9, 47), (-9, 43)],
    [(-6, 35), (0, 36), (10, 37), (11, 34), (20, 32), (30, 31), (33, 30),
     (35, 28), (38, 22), (40, 15), (43, 12), (48, 11), (51, 12), (45, 5),
     (42, -2), (40, -10), (40, -16), (36, -22), (33, -27), (28, -33),
     (20, -35), (17, -32), (15, -27), (13, -18), (12, -12), (13, -6),
     (9, -1), (9, 4), (4, 6), (-2, 5), (-8, 5), (-13, 8), (-17, 12),
     (-17, 15), (-16, 20), (-15, 25), (-13, 28), (-10, 31), (-6, 35)],
    [(44, -16), (47, -15), (50, -18), (48, -22), (46, -25), (44, -24),
     (43, -20), (44, -16)],
    [(113, -22), (114, -28), (115, -33), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -36), (140, -38), (145, -38), (147, -39),
     (150, -37), (150, -33), (153, -30), (153, -27), (151, -24), (149, -20),
     (146, -19), (143, -15), (142, -11), (142, -15), (141, -18), (140, -21),
     (139, -25), (136, -28), (134, -31), (130, -32), (126, -32), (122, -34),
     (118, -35), (114, -30), (113, -25), (113, -22)],
    [(167, -45), (170, -44), (172, -42), (174, -41), (176, -38), (178, -37),
     (176, -40), (174, -42), (172, -44), (169, -46), (167, -45)],
    [(130, 31), (132, 33), (134, 34), (136, 35), (138, 36), (140, 37),
     (141, 39), (141, 41), (140, 42), (139, 38), (137, 35), (135, 34),
     (133, 34), (131, 32), (130, 31)],
    [(95, 5), (99, 1), (103, -3), (106, -6), (102, -4), (98, 2), (95, 5)],
    [(109, 1), (113, 3), (117, 5), (119, 2), (117, -2), (113, -3),
     (110, -2), (109, 1)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (147, -9),
     (142, -7), (137, -5), (132, -3), (131, -1)],
]

# story number -> (lon, lat) for map pins 1-13
PINS = {
    1: (-74, 40.7), 2: (4.3, 50.8), 3: (72.8, 19.1), 4: (34.3, 31.4),
    5: (56.3, 26.6), 6: (50.2, 26.6), 7: (30.5, 50.4), 8: (6.1, 46.2),
    9: (90.4, 23.8), 10: (149.1, -35.3), 11: (127, 37.5), 12: (116, 40),
    13: (-77, 38.9),
}
PIN_NUDGE = {6: (0, 7), 8: (-7, 5), 2: (4, -4), 13: (-6, 6), 5: (3, -3)}


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 238, 240))
    def proj(lon, lat):
        return (x + (lon + 180) / 360.0 * w, y + (88 - lat) / 148.0 * h)
    for poly in LAND:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=(196, 205, 178))
    for num, (lon, lat) in PINS.items():
        px, py = proj(lon, lat)
        dx, dy = PIN_NUDGE.get(num, (0, 0))
        px, py = px + dx, py + dy
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=2)
        centre(d, px, py - 6, str(num), fnt(SANS_B, 9), fill=(255, 255, 255))


# ----------------------------------------------------------------- cards

def status_chip(d, x, y, status):
    f = fnt(SANS_B, 9)
    tw = d.textlength(status, font=f)
    d.rectangle([x, y, x + tw + 10, y + 14], fill=STATUS_FILL[status])
    text(d, (x + 5, y + 2), status, f, fill=(255, 255, 255))
    return tw + 10


def num_badge(d, x, y, num, r=11):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED, outline=(255, 255, 255), width=2)
    centre(d, x + r, y + r - 7, str(num), fnt(SANS_B, 12), fill=(255, 255, 255))


def lead_card(d, x, y, w, h, story):
    num, region, kicker, head, summ, src, status, scene = story
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER)
    ih = 88
    SCENES[scene](d, x + 1, y + 1, w - 2, ih)
    d.rectangle([x, y + ih, x + w, y + ih + 1], fill=BORDER)
    num_badge(d, x + 7, y + 7, num)
    ty = y + ih + 6
    text(d, (x + 10, ty), kicker, fnt(SANS_B, 9), fill=RED)
    ty += 13
    hf = fnt(SERIF_B, 18)
    for line in wrap(d, head, hf, w - 20)[:3]:
        text(d, (x + 10, ty), line, hf)
        ty += 22
    sf = fnt(SANS, 12)
    for line in wrap(d, summ, sf, w - 20)[:3]:
        text(d, (x + 10, ty), line, sf, fill=(52, 50, 46))
        ty += 14
    fy = y + h - 15
    text(d, (x + 10, fy), "SOURCE: " + src.upper(), fnt(SANS, 9), fill=MUTED)
    cw = d.textlength(status, font=fnt(SANS_B, 9)) + 10
    status_chip(d, x + w - cw - 8, fy - 1, status)


def small_card(d, x, y, w, h, story):
    num, region, kicker, head, summ, src, status, scene = story
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER)
    ih = 36
    SCENES[scene](d, x + 1, y + 1, w - 2, ih)
    num_badge(d, x + 5, y + 5, num, r=9)
    ty = y + ih + 4
    text(d, (x + 7, ty), kicker, fnt(SANS_B, 8), fill=RED)
    ty += 11
    hf = fnt(SANS_B, 12)
    for line in wrap(d, head, hf, w - 14)[:2]:
        text(d, (x + 7, ty), line, hf)
        ty += 14
    sf = fnt(SANS, 9)
    for line in wrap(d, summ, sf, w - 14)[:2]:
        text(d, (x + 7, ty), line, sf, fill=(52, 50, 46))
        ty += 11
    fy = y + h - 13
    text(d, (x + 7, fy), src.upper(), fnt(SANS, 8), fill=MUTED)
    cw = d.textlength(status, font=fnt(SANS_B, 8)) + 8
    f8 = fnt(SANS_B, 8)
    d.rectangle([x + w - cw - 6, fy - 1, x + w - 6, fy + 11],
                fill=STATUS_FILL[status])
    text(d, (x + w - cw - 2, fy + 1), status, f8, fill=(255, 255, 255))


# ------------------------------------------------------------------ page

def region_counts():
    counts = {code: 0 for code in stories.REGIONS}
    for s in stories.LEADS + stories.CARDS:
        counts[s[1]] += 1
    for s in stories.ALSO:
        counts[s[0]] += 1
    return counts


def build(path):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    M = 16
    CW = W - 2 * M
    y = 4

    # kicker
    text(d, (M, y), "THE DAY IN WORLD NEWS", fnt(SANS_B, 11), fill=NAVY)
    right = "50 STORIES - 9 REGIONS - ONE DAY"
    rw = d.textlength(right, font=fnt(SANS_B, 11))
    text(d, (W - M - rw, y), right, fnt(SANS_B, 11), fill=RED)
    y += 18
    d.line([M, y, W - M, y], fill=INK, width=2)
    y += 4

    # masthead: the date is the headline
    mast = "Thursday 26 November 2026"
    mf = fit_font(d, mast, SERIF_B, CW, 66)
    centre(d, W / 2, y, mast, mf)
    y += 66
    d.line([M, y, W - M, y], fill=RED, width=3)
    y += 7

    # sub-headline
    sf = fnt(SERIF_I, 15)
    for line in wrap(d, stories.SUBHEAD, sf, CW - 60):
        centre(d, W / 2, y, line, sf, fill=(150, 30, 40))
        y += 19
    y += 1

    # stat strip
    sh = 30
    stats = [("50", "STORIES"), ("9", "REGIONS"), ("19", "NAMED SOURCES")]
    bw = (CW - 16) / 3
    for i, (big, small) in enumerate(stats):
        bx = M + i * (bw + 8)
        d.rectangle([bx, y, bx + bw, y + sh], outline=BORDER, fill=CARD)
        bf = fnt(SERIF_B, 20)
        tw = d.textlength(big, font=bf)
        text(d, (bx + 14, y + 4), big, bf, fill=RED)
        text(d, (bx + 22 + tw, y + 9), small, fnt(SANS_B, 11), fill=INK)
    y += sh + 4

    # region bar + counts
    counts = region_counts()
    total = sum(counts.values())
    bx = M
    for code, (label, colour) in stories.REGIONS.items():
        seg = CW * counts[code] / total
        d.rectangle([bx, y, bx + seg, y + 8], fill=colour)
        bx += seg
    y += 11
    parts = ["%s %d" % (stories.REGIONS[c][0], counts[c]) for c in stories.REGIONS]
    centre(d, W / 2, y, " - ".join(parts), fnt(SANS, 11), fill=MUTED)
    y += 15

    # lead cards
    lh = 200
    lw = (CW - 16) / 3
    for i, s in enumerate(stories.LEADS):
        lead_card(d, M + i * (lw + 8), y, lw, lh, s)
    y += lh + 4

    # small cards, two rows of five
    ch = 124
    cw2 = (CW - 32) / 5
    for r in range(2):
        for c in range(5):
            s = stories.CARDS[r * 5 + c]
            small_card(d, M + c * (cw2 + 8), y + r * (ch + 6), cw2, ch, s)
    y += 2 * ch + 6 + 4

    # the day in numbers
    nh = 50
    d.rectangle([M, y, W - M, y + nh], fill=NAVY)
    cell = CW / 6
    for i, (big, cap) in enumerate(stories.NUMBERS):
        cx = M + i * cell
        text(d, (cx + 9, y + 5), big, fnt(SERIF_B, 15), fill=(255, 205, 90))
        cf = fnt(SANS, 8)
        for j, line in enumerate(wrap(d, cap, cf, cell - 16)[:2]):
            text(d, (cx + 9, y + 24 + j * 9.5), line, cf, fill=(225, 232, 240))
    y += nh + 4

    # bottom: map + timeline (left), ALSO list (right)
    bot_y = y
    map_w = 438
    text(d, (M, bot_y), "WHERE IT HAPPENED - PINS 1-13", fnt(SANS_B, 10), fill=NAVY)
    draw_map(d, M, bot_y + 14, map_w, 96)
    ty = bot_y + 116
    text(d, (M, ty), "THE DAY IN UTC", fnt(SANS_B, 10), fill=NAVY)
    ty += 13
    tf = fnt(SANS, 9)
    half = (len(stories.TIMELINE) + 1) // 2
    for col in range(2):
        for row in range(half):
            idx = col * half + row
            if idx >= len(stories.TIMELINE):
                break
            t, txt = stories.TIMELINE[idx]
            text(d, (M + col * (map_w / 2), ty + row * 11.5),
                 "%s  %s" % (t, txt), tf, fill=(52, 50, 46))
    # ALSO list
    ax = M + map_w + 14
    aw = W - M - ax
    text(d, (ax, bot_y), "ALSO ON THURSDAY 26 NOVEMBER - STORIES 14-50",
         fnt(SANS_B, 10), fill=NAVY)
    af = fnt(SANS, 9)
    colw = aw / 2
    per = (len(stories.ALSO) + 1) // 2
    for col in range(2):
        for row in range(per):
            idx = col * per + row
            if idx >= len(stories.ALSO):
                break
            region, txt, src = stories.ALSO[idx]
            num = 14 + idx
            line = "%d. %s - %s" % (num, txt, src)
            lines = wrap(d, line, af, colw - 8)
            text(d, (ax + col * colw, bot_y + 15 + row * 10.2),
                 lines[0], af, fill=(40, 38, 34))
    y = bot_y + 15 + per * 10.2 + 2

    # date check
    d.rectangle([M, y, W - M, y + 50], outline=RED, width=1)
    text(d, (M + 8, y + 3), "DATE CHECK - LEFT OUT, NOT 26 NOVEMBER:",
         fnt(SANS_B, 9), fill=RED)
    df = fnt(SANS, 8)
    half = (len(stories.DATE_CHECK) + 1) // 2
    for col in range(2):
        for row in range(half):
            idx = col * half + row
            if idx >= len(stories.DATE_CHECK):
                break
            text(d, (M + 8 + col * (CW / 2), y + 14 + row * 9),
                 "x " + stories.DATE_CHECK[idx], df, fill=(70, 60, 55))
    y += 53

    # footers
    centre(d, W / 2, y, stories.FOOTER_MAIN, fnt(SERIF_I, 12), fill=INK)
    y += 13
    centre(d, W / 2, y, stories.FOOTER_HOW, fnt(SANS, 8), fill=MUTED)
    y += 10
    centre(d, W / 2, y, stories.SOURCES_LINE, fnt(SANS, 8), fill=MUTED)
    y += 11
    print("final y:", y)
    img.save(path, "PNG")
    return path


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    build(out)
    print("wrote", out, os.path.getsize(out), "bytes")
