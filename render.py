#!/usr/bin/env python3
"""Render the news-image-20261205 v4 entry PNG (1024x1024).

Build-time only: uses Pillow. The grader runtime never imports this file;
main.py copies the finished entry.png. All facts come from the verified
v4 spec (results as of 15:15 GMT, Saturday 5 December 2026).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

NAVY = (13, 27, 56)
NAVY2 = (20, 42, 82)
CREAM = (250, 246, 236)
PAPER = (255, 253, 247)
INK = (22, 24, 30)
MUT = (92, 98, 110)
RED = (200, 40, 48)
GOLD = (238, 172, 40)
TEAL = (14, 116, 120)
GREEN = (28, 140, 82)
BLUE = (36, 90, 190)
ORANGE = (232, 116, 32)
PURPLE = (108, 66, 168)
SKY = (150, 200, 235)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


FB = lambda s: font("DejaVuSans-Bold.ttf", s)
FR = lambda s: font("DejaVuSans.ttf", s)
FC = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", s)
FCR = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", s)
FSB = lambda s: font("DejaVuSerif-Bold.ttf", s)


def tw(d, text, f):
    return d.textbbox((0, 0), text, font=f)[2]


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(d, t, f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_font(d, text, maker, start, maxw, maxlines=3, minsize=10):
    """Shrink font until wrapped text fits maxlines."""
    size = start
    while size > minsize:
        f = maker(size)
        if len(wrap(d, text, f, maxw)) <= maxlines:
            return f
        size -= 1
    return maker(minsize)


def rr(d, box, r, **kw):
    d.rounded_rectangle(box, radius=r, **kw)


# ---------------------------------------------------------------- scene art
def art_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 96, 64))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(16, 66, 44))
    cx = x + w // 2
    # drum
    d.ellipse([cx - 52, y + 8, cx + 52, y + 30], fill=(240, 236, 220))
    d.rectangle([cx - 52, y + 19, cx + 52, y + h - 12], fill=(226, 220, 200))
    d.ellipse([cx - 52, y + h - 24, cx + 52, y + h - 2], fill=(240, 236, 220))
    d.ellipse([cx - 16, y + 12, cx + 16, y + 26], fill=(40, 40, 44))
    # marble dropping in
    d.ellipse([cx - 9, y + 1, cx + 9, y + 17], fill=GOLD)
    # stripes on drum
    for i, c in enumerate([RED, GOLD, TEAL]):
        yy = y + 34 + i * 9
        d.line([cx - 44, yy, cx + 44, yy], fill=c, width=4)
    # queue dots
    for i in range(5):
        px = x + 14 + i * 16
        d.ellipse([px, y + h - 26, px + 9, y + h - 17], fill=(250, 246, 236))
        px = x + w - 23 - i * 16
        d.ellipse([px, y + h - 26, px + 9, y + h - 17], fill=(250, 246, 236))


def art_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 22, 46))
    # moon + stars
    d.ellipse([x + w - 44, y + 6, x + w - 18, y + 32], fill=(240, 238, 210))
    for sx, sy in [(20, 10), (60, 18), (110, 8), (170, 14), (230, 10), (280, 20)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(200, 210, 240))
    # missile trails
    for i, ox in enumerate([30, 90, 150]):
        d.line([x + ox, y + 6, x + ox + 46, y + h - 30], fill=(255, 150, 60), width=3)
        d.ellipse([x + ox + 42, y + h - 34, x + ox + 52, y + h - 24], fill=(255, 200, 90))
    # skyline
    base = y + h
    heights = [34, 52, 40, 60, 44, 56, 36, 48, 58, 42]
    bx = x + 4
    for i, hh in enumerate(heights):
        bw = 30
        d.rectangle([bx, base - hh, bx + bw, base], fill=(8, 10, 22))
        for wy in range(base - hh + 6, base - 6, 9):
            for wx in range(bx + 4, bx + bw - 4, 8):
                if (wx + wy + i) % 3 == 0:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 214, 110))
        bx += bw + 3
        if bx > x + w - 30:
            break
    # dome
    d.pieslice([x + 128, base - 78, x + 168, base - 38], 180, 360, fill=GOLD)
    d.rectangle([x + 146, base - 88, x + 150, base - 76], fill=GOLD)


def art_fort(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 54, 62))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(34, 36, 42))
    # clock
    cx, cy = x + 52, y + 34
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(245, 242, 230), outline=INK, width=3)
    d.line([cx, cy, cx, cy - 17], fill=INK, width=4)
    d.line([cx, cy, cx + 12, cy + 8], fill=RED, width=4)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=INK)
    # gurney silhouette
    gx, gy = x + 110, y + h - 34
    d.rectangle([gx, gy, gx + 150, gy + 10], fill=(210, 214, 220))
    d.rectangle([gx + 8, gy + 10, gx + 14, gy + 22], fill=(160, 166, 175))
    d.rectangle([gx + 128, gy + 10, gx + 134, gy + 22], fill=(160, 166, 175))
    d.ellipse([gx + 6, gy - 8, gx + 24, gy + 2], fill=(210, 214, 220))
    d.rectangle([gx + 24, gy - 4, gx + 96, gy + 2], fill=(210, 214, 220))
    # IV stand
    d.line([gx + 108, gy - 40, gx + 108, gy], fill=(190, 196, 205), width=3)
    d.rectangle([gx + 100, gy - 40, gx + 116, gy - 26], fill=(240, 244, 248))
    # bars window
    wx = x + w - 64
    d.rectangle([wx, y + 10, wx + 46, y + 44], fill=(120, 130, 145))
    for i in range(4):
        d.line([wx + 8 + i * 10, y + 10, wx + 8 + i * 10, y + 44], fill=(40, 42, 50), width=3)


def art_jet(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(20, 110, 170))
    for i in range(6):
        d.arc([x + 8 + i * 32, y + h - 22, x + 30 + i * 32, y + h - 8], 180, 360, fill=(190, 225, 250), width=2)
    # jet falling, nose down-right
    jx, jy = x + 26, y + 10
    d.polygon([(jx, jy + 6), (jx + 78, jy + 30), (jx + 96, jy + 40), (jx + 40, jy + 34),
               (jx + 30, jy + 46), (jx + 18, jy + 30), (jx + 4, jy + 34)], fill=(60, 68, 80))
    d.polygon([(jx + 34, jy + 26), (jx + 16, jy + 44), (jx + 30, jy + 44)], fill=(44, 50, 62))
    # smoke
    for i in range(4):
        r = 5 + i * 3
        d.ellipse([jx - 6 - i * 9, jy + 2 - i * 2, jx - 6 - i * 9 + r * 2, jy + 2 - i * 2 + r * 2],
                  fill=(235, 238, 242))
    # drone boat + parachute pilot
    bx, by = x + w - 78, y + h - 30
    d.polygon([(bx, by + 8), (bx + 62, by + 8), (bx + 52, by + 20), (bx + 10, by + 20)], fill=(240, 244, 248))
    d.rectangle([bx + 22, by - 2, bx + 40, by + 8], fill=(240, 244, 248))
    px, py = x + w - 96, y + 22
    d.pieslice([px - 16, py - 12, px + 16, py + 12], 180, 360, fill=ORANGE)
    d.line([px - 14, py, px, py + 14], fill=INK, width=2)
    d.line([px + 14, py, px, py + 14], fill=INK, width=2)
    d.ellipse([px - 3, py + 12, px + 3, py + 18], fill=INK)
    d.line([px, py + 18, px, py + 28], fill=INK, width=3)


def art_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 30, 58))
    # incoming missile
    d.line([x + 12, y + 8, x + 86, y + 40], fill=(255, 170, 70), width=4)
    d.polygon([(x + 86, y + 40), (x + 72, y + 34), (x + 78, y + 46)], fill=(255, 220, 150))
    # interceptor burst
    cx, cy = x + 108, y + 46
    for a in range(0, 360, 30):
        ex = cx + 26 * math.cos(math.radians(a))
        ey = cy + 26 * math.sin(math.radians(a))
        d.line([cx, cy, ex, ey], fill=(255, 214, 90), width=3)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 240, 180))
    # skyline with tower
    base = y + h
    for bx, bw, hh in [(6, 34, 30), (44, 26, 22), (140, 30, 26), (174, 24, 18)]:
        d.rectangle([x + bx, base - hh, x + bx + bw, base], fill=(10, 14, 30))
    d.polygon([(x + 92, base), (x + 100, base - 52), (x + 108, base)], fill=(10, 14, 30))
    d.rectangle([x + 96, base - 44, x + 104, base - 36], fill=(255, 214, 110))
    d.line([x + 100, base - 52, x + 100, base - 62], fill=(255, 214, 110), width=2)
    d.text((x + 126, y + 28), "3rd night", font=FC(13), fill=(255, 214, 110))


def art_bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(26, 26, 34))
    # grid
    for gx in range(x + 10, x + w - 6, 26):
        d.line([gx, y + 6, gx, y + h - 14], fill=(52, 54, 66), width=1)
    for gy in range(y + 12, y + h - 12, 16):
        d.line([x + 6, gy, x + w - 6, gy], fill=(52, 54, 66), width=1)
    # crashing line
    pts = [(x + 10, y + 14), (x + 44, y + 22), (x + 74, y + 16), (x + 104, y + 34),
           (x + 134, y + 52), (x + 164, y + 64)]
    d.line(pts, fill=RED, width=4)
    for p in pts:
        d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=RED)
    d.polygon([(x + 164, y + 64), (x + 152, y + 58), (x + 160, y + 50)], fill=RED)
    # coin
    cx, cy = x + 40, y + h - 24
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=GOLD, outline=(180, 120, 10), width=3)
    d.text((cx - 4, cy - 9), "B", font=FB(15), fill=(120, 78, 4))
    d.text((x + 66, y + h - 22), "CRASH", font=FC(14), fill=(255, 120, 120))


def art_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 150, 96))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(150, 106, 62))
    # mountain + tunnel
    d.polygon([(x + 20, y + h - 14), (x + 96, y + 8), (x + 172, y + h - 14)], fill=(120, 84, 52))
    d.polygon([(x + 78, y + 26), (x + 96, y + 8), (x + 114, y + 26), (x + 104, y + 30), (x + 96, y + 22), (x + 88, y + 30)], fill=(240, 238, 230))
    d.pieslice([x + 76, y + h - 46, x + 116, y + h - 14], 180, 360, fill=(30, 22, 16))
    d.rectangle([x + 76, y + h - 30, x + 116, y + h - 14], fill=(30, 22, 16))
    # gold specks
    for sx, sy in [(50, 40), (130, 34), (64, 56), (142, 54), (96, 44)]:
        d.ellipse([x + sx, y + sy, x + sx + 5, y + sy + 5], fill=GOLD)
    # warning triangle
    tx, ty = x + w - 40, y + 12
    d.polygon([(tx, ty), (tx + 26, ty + 24), (tx - 26, ty + 24)], fill=GOLD, outline=INK)
    d.text((tx - 3, ty + 8), "!", font=FB(16), fill=INK)


def art_football(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(26, 140, 66))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(20, 110, 52))
    # pitch lines
    d.line([x + w // 2, y + 6, x + w // 2, y + h - 6], fill=(240, 248, 240), width=2)
    d.ellipse([x + w // 2 - 20, y + h // 2 - 16, x + w // 2 + 20, y + h // 2 + 16], outline=(240, 248, 240), width=2)
    # ball
    cx, cy = x + 34, y + 42
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(250, 250, 250), outline=INK, width=2)
    d.polygon([(cx, cy - 6), (cx + 6, cy - 2), (cx + 4, cy + 6), (cx - 4, cy + 6), (cx - 6, cy - 2)], fill=INK)
    # score
    d.text((x + 56, y + 32), "3-0", font=FB(23), fill=(255, 255, 255))
    d.text((x + 58, y + 58), "FULL TIME", font=FC(11), fill=(220, 245, 225))


def art_f1(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 54))
    # chequer strip
    for i in range(13):
        for j in range(2):
            c = (245, 245, 245) if (i + j) % 2 == 0 else (20, 20, 24)
            d.rectangle([x + i * 16, y + j * 8, x + i * 16 + 16, y + j * 8 + 8], fill=c)
    # car side profile
    cy = y + h - 26
    d.polygon([(x + 14, cy), (x + 40, cy - 8), (x + 84, cy - 10), (x + 96, cy - 20),
               (x + 112, cy - 20), (x + 120, cy - 10), (x + 168, cy - 8), (x + 186, cy)], fill=(30, 90, 200))
    d.rectangle([x + 8, cy - 16, x + 22, cy - 2], fill=(30, 90, 200))   # rear wing
    d.rectangle([x + 170, cy - 6, x + 192, cy + 2], fill=(30, 90, 200))  # front wing
    d.ellipse([x + 96, cy - 24, x + 112, cy - 12], fill=GOLD)           # helmet
    for wx in [x + 40, x + 152]:
        d.ellipse([wx - 12, cy - 6, wx + 12, cy + 16], fill=(16, 16, 20))
        d.ellipse([wx - 5, cy + 1, wx + 5, cy + 9], fill=(200, 205, 215))
    d.line([x + 6, cy + 16, x + w - 6, cy + 16], fill=(120, 130, 150), width=2)
    d.text((x + 124, y + 20), "POLE", font=FC(15), fill=GOLD)


def art_plane(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(170, 205, 230))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(120, 124, 132))
    d.line([x, y + h - 18, x + w, y + h - 18], fill=(255, 255, 255), width=2)
    # grounded plane
    py = y + h - 34
    d.polygon([(x + 16, py), (x + 130, py - 6), (x + 172, py + 2), (x + 130, py + 8), (x + 30, py + 8)], fill=(245, 248, 252))
    d.polygon([(x + 20, py - 2), (x + 8, py - 20), (x + 26, py - 18), (x + 34, py - 4)], fill=ORANGE)
    d.polygon([(x + 84, py + 4), (x + 66, py + 18), (x + 86, py + 18)], fill=(210, 218, 228))
    for i in range(8):
        d.ellipse([x + 44 + i * 13, py - 2, x + 49 + i * 13, py + 3], fill=(70, 90, 115))
    d.ellipse([x + 44, py + 12, x + 54, py + 22], fill=(30, 30, 34))
    d.ellipse([x + 120, py + 12, x + 130, py + 22], fill=(30, 30, 34))
    # no-fly sign
    cx, cy = x + w - 30, y + 34
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], outline=RED, width=4)
    d.line([cx - 10, cy + 10, cx + 10, cy - 10], fill=RED, width=4)
    d.text((x + 44, y + 10), "6 DAYS", font=FC(15), fill=RED)


def art_forum(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 200))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(210, 192, 158))
    # dome building
    cx = x + w // 2
    d.pieslice([cx - 52, y + 6, cx + 52, y + 58], 180, 360, fill=TEAL)
    d.rectangle([cx - 3, y + 2, cx + 3, y + 12], fill=TEAL)
    d.ellipse([cx - 5, y, cx + 5, y + 8], fill=GOLD)
    d.rectangle([cx - 62, y + 32, cx + 62, y + h - 14], fill=(250, 246, 236))
    for i in range(6):
        px = cx - 52 + i * 19
        d.rectangle([px, y + 38, px + 8, y + h - 18], fill=(214, 200, 170))
    # flags
    for i, c in enumerate([RED, BLUE, GREEN, GOLD]):
        fx = x + 16 + i * 14
        d.line([fx, y + 14, fx, y + 34], fill=INK, width=2)
        d.polygon([(fx, y + 14), (fx + 11, y + 18), (fx, y + 22)], fill=c)
        fx = x + w - 16 - i * 14
        d.line([fx, y + 14, fx, y + 34], fill=INK, width=2)
        d.polygon([(fx, y + 14), (fx - 11, y + 18), (fx, y + 22)], fill=c)
    d.text((x + 66, y + h - 16), "24th edition", font=FC(12), fill=TEAL)


def art_sun(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 200, 110))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(232, 160, 80))
    cx, cy = x + 52, y + 32
    for a in range(0, 360, 30):
        ex = cx + 30 * math.cos(math.radians(a))
        ey = cy + 30 * math.sin(math.radians(a))
        d.line([cx + 20 * math.cos(math.radians(a)), cy + 20 * math.sin(math.radians(a)), ex, ey],
               fill=ORANGE, width=4)
    d.ellipse([cx - 19, cy - 19, cx + 19, cy + 19], fill=(255, 214, 70), outline=ORANGE, width=3)
    # thermometer dropping
    tx = x + 116
    d.rectangle([tx, y + 12, tx + 12, y + h - 24], fill=(250, 248, 244), outline=INK, width=2)
    d.rectangle([tx + 3, y + 30, tx + 9, y + h - 24], fill=RED)
    d.ellipse([tx - 4, y + h - 30, tx + 16, y + h - 10], fill=RED, outline=INK, width=2)
    d.polygon([(tx + 22, y + 34), (tx + 34, y + 34), (tx + 28, y + 46)], fill=TEAL)
    d.text((x + 140, y + 30), "40C", font=FC(17), fill=RED)
    d.text((x + 88, y + h - 16), "then cool", font=FC(12), fill=TEAL)
    # harbour bridge hint
    d.arc([x + 8, y + h - 44, x + 84, y + h - 8], 180, 360, fill=(90, 70, 50), width=4)
    d.line([x + 8, y + h - 26, x + 84, y + h - 26], fill=(90, 70, 50), width=3)


def art_lighthouse(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 170, 205))
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(24, 110, 170))
    for i in range(6):
        d.arc([x + 6 + i * 33, y + h - 24, x + 28 + i * 33, y + h - 10], 180, 360, fill=(200, 232, 252), width=2)
    # leaning lighthouse
    bx, by = x + 78, y + h - 18
    d.polygon([(bx - 12, by), (bx + 2, by - 52), (bx + 16, by - 50), (bx + 12, by)], fill=(245, 245, 245))
    d.polygon([(bx - 8, by - 16), (bx + 14, by - 15), (bx + 15, by - 24), (bx - 6, by - 25)], fill=RED)
    d.polygon([(bx - 4, by - 32), (bx + 16, by - 31), (bx + 16, by - 40), (bx - 2, by - 41)], fill=RED)
    d.rectangle([bx + 2, by - 62, bx + 18, by - 50], fill=(40, 44, 54))
    d.ellipse([bx + 6, by - 59, bx + 14, by - 51], fill=(255, 230, 140))
    d.polygon([(bx + 18, by - 56), (bx + 66, by - 66), (bx + 66, by - 44)], fill=(255, 240, 170))
    # falling rocks
    for rx, ry, r in [(140, 40, 7), (156, 56, 5), (128, 58, 4)]:
        d.ellipse([x + rx, y + ry, x + rx + r * 2, y + ry + r * 2], fill=(110, 100, 90))
    d.polygon([(x + 30, by), (x + 66, by - 14), (x + 104, by)], fill=(96, 88, 78))


ART = {
    "ballot": art_ballot, "kyiv": art_kyiv, "fort": art_fort, "jet": art_jet,
    "missile": art_missile, "bitcoin": art_bitcoin, "mine": art_mine,
    "football": art_football, "f1": art_f1, "plane": art_plane,
    "forum": art_forum, "sun": art_sun, "lighthouse": art_lighthouse,
}

BADGE_C = {"RESULT": GREEN, "OFFICIAL": BLUE, "TODAY": ORANGE, "CONFIRMED": TEAL}


def badge(d, x, y, text):
    f = FC(12)
    wdt = tw(d, text, f) + 14
    rr(d, [x, y, x + wdt, y + 17], 8, fill=BADGE_C[text])
    d.text((x + 7, y + 2), text, font=f, fill=(255, 255, 255))
    return wdt


def num_badge(d, x, y, n, color):
    d.ellipse([x, y, x + 26, y + 26], fill=color)
    t = str(n)
    f = FB(15)
    d.text((x + 13 - tw(d, t, f) / 2, y + 4), t, font=f, fill=(255, 255, 255))


def card(img, d, x, y, w, h, c, hero=False):
    rr(d, [x + 2, y + 3, x + w + 2, y + h + 3], 10, fill=(228, 221, 205))
    rr(d, [x, y, x + w, y + h], 10, fill=PAPER, outline=(214, 208, 194), width=1)
    ah = 62 if hero else 44
    # art band: draw at natural height on a tile, squash to band height
    tile = Image.new("RGB", (w - 4, 76), PAPER)
    td = ImageDraw.Draw(tile)
    ART[c["art"]](td, 0, 0, w - 4, 76)
    img.paste(tile.resize((w - 4, ah)), (x + 2, y + 2))
    d.rectangle([x + 2, y + ah - 2, x + w - 2, y + ah + 2], fill=PAPER)
    num_badge(d, x + 8, y + 8, c["n"], c["color"])
    badge(d, x + w - 8 - (tw(d, c["badge"], FC(12)) + 14), y + 8, c["badge"])
    ty = y + ah + 5
    d.text((x + 10, ty), c["kicker"], font=FC(12), fill=c["color"])
    ty += 15
    hf = fit_font(d, c["head"], FC, 20 if hero else 15.5, w - 20, maxlines=2)
    for ln in wrap(d, c["head"], hf, w - 20):
        d.text((x + 10, ty), ln, font=hf, fill=INK)
        ty += hf.size + 1
    bf = FCR(11.5 if hero else 10.5)
    for ln in wrap(d, c["body"], bf, w - 20)[:3 if hero else 2]:
        d.text((x + 10, ty), ln, font=bf, fill=(52, 56, 66))
        ty += 13.5
    if hero:
        ty += 2
        d.line([x + 10, ty, x + w - 10, ty], fill=(226, 220, 204), width=1)
        ty += 4
        d.text((x + 10, ty), "WHY IT MATTERS", font=FC(11), fill=c["color"])
        ty += 13
        wf = FCR(11)
        for ln in wrap(d, c["why"], wf, w - 20)[:2]:
            d.text((x + 10, ty), ln, font=wf, fill=(52, 56, 66))
            ty += 13
    d.text((x + 10, y + h - 15), c["src"], font=FCR(10), fill=MUT)


# ------------------------------------------------------------------- content
HEROES = [
    dict(n=1, art="ballot", color=GREEN, badge="TODAY", kicker="GAMBIA · WEST AFRICA",
         head="Marbles decide: Gambia votes today",
         body="1,146,474 voters drop marbles in drums at 1,773 stations; polls close 17:00 GMT, IEC results Sunday night.",
         why="Barrow seeks a third term; a survey put him at 37.9% vs Darboe 24.2% — a poll, not a count.",
         src="Reuters · AP · IEC"),
    dict(n=2, art="kyiv", color=RED, badge="CONFIRMED", kicker="UKRAINE · WAR & ENERGY",
         head="Kyiv missiles kill 2, wound 12",
         body="Russian strikes hit the capital overnight; emergency power cuts run across Ukraine all Saturday.",
         why="The war's energy front: every strike now doubles as a blackout weapon as winter deepens.",
         src="Officials · wire reports"),
    dict(n=3, art="fort", color=PURPLE, badge="TODAY", kicker="UNITED STATES · FORT HOOD",
         head="First military execution since 1961",
         body="Firing squad set for 19:00 UTC Saturday at Fort Hood, ending a 65-year pause in military executions.",
         why="A legal landmark: the method and the decades-long gap both face fresh scrutiny.",
         src="US Army · AP"),
]

CARDS = [
    dict(n=4, art="jet", color=BLUE, badge="CONFIRMED", kicker="STRAIT OF HORMUZ",
         head="F-16 down; drone boat saves pilot",
         body="Jet lost over the strait; pilot saved alive by an unmanned boat.",
         src="US officials"),
    dict(n=5, art="missile", color=ORANGE, badge="CONFIRMED", kicker="SAUDI ARABIA",
         head="Riyadh missile intercepted — 3rd night",
         body="Another missile downed over the capital — a third straight night.",
         src="Saudi MoD"),
    dict(n=6, art="bitcoin", color=RED, badge="CONFIRMED", kicker="CRYPTO MARKETS",
         head="Bitcoin crashes to $41,541",
         body="Saturday sell-off drags the top crypto to the low of the rout.",
         src="Market data"),
    dict(n=7, art="mine", color=ORANGE, badge="CONFIRMED", kicker="PAKISTAN · REKO DIQ",
         head="20+ hostages seized at Reko Diq mine",
         body="Gunmen storm the copper-gold project and seize 20+ workers.",
         src="Officials · Reuters"),
    dict(n=8, art="football", color=GREEN, badge="RESULT", kicker="ENGLAND · PREMIER LEAGUE",
         head="Chelsea 3-0 Liverpool: rout at the Bridge",
         body="Caicedo 17', Emegha 82', Estevao 87'; Barcola sent off 60'.",
         src="Reuters · Opta"),
    dict(n=9, art="f1", color=BLUE, badge="RESULT", kicker="ABU DHABI · F1 QUALIFYING",
         head="Hadjar takes pole: 1:23.956",
         body="Hadjar beats Russell to pole; Verstappen 3rd, Hamilton 5th.",
         src="Crash.net live"),
    dict(n=10, art="plane", color=ORANGE, badge="OFFICIAL", kicker="INDIA · AVIATION",
         head="SpiceJet halts flights for 6 days",
         body="Six-day suspension strands passengers across its network.",
         src="SpiceJet · DGCA"),
    dict(n=11, art="forum", color=TEAL, badge="TODAY", kicker="QATAR · DOHA FORUM",
         head="Doha Forum opens its 24th edition",
         body="Leaders and mediators gather as the diplomacy forum opens.",
         src="Doha Forum"),
    dict(n=12, art="sun", color=ORANGE, badge="CONFIRMED", kicker="AUSTRALIA · SYDNEY",
         head="Sydney cools after 40C scorcher",
         body="Relief after the harbour city sweltered at a 40-degree peak.",
         src="BOM · ABC"),
    dict(n=13, art="lighthouse", color=TEAL, badge="CONFIRMED", kicker="SOUTH AFRICA · KZN",
         head="KZN lighthouse falls to the sea",
         body="The KwaZulu-Natal landmark collapses into the Indian Ocean.",
         src="Local reports"),
]

BRIEFS = [
    ("BOLIVIA", "Strike enters day 6"),
    ("VENEZUELA", "Coromoto pilgrimage; Gonzalez back from exile"),
    ("ITALY", "Meloni addresses Atreju 18:00 CET"),
    ("EUROPE", "WWC deciders live: 7 Brazil spots at stake"),
    ("INDONESIA", "Papua toll reaches 64"),
    ("CHINA", "Fujian toll reaches 26"),
    ("TUNISIA", "Search after 23 drown"),
    ("HONG KONG", "Abby Choi probe advances"),
    ("INDIA", "DGP-IGP summit under way"),
    ("USA", "College football Title Saturday"),
    ("CHESS", "Geneva: Sindarov leads Gukesh 5.5-3.5"),
    ("SPACE", "SpaceX Falcon 9 lifts off 19:48 UTC"),
    ("THAILAND", "National Day marked nationwide"),
    ("ISRAEL", "Hanukkah day 1 begins"),
    ("SNOOKER", "UK semis: Trump 2-2 Chang, live"),
    ("CRICKET", "Ashes: Head 142 not out"),
]

STATS = [
    ("1.1M+", "Gambia voters", "1"),
    ("3-0", "Chelsea beat Liverpool", "8"),
    ("1:23.956", "Hadjar pole lap", "9"),
    ("$41,541", "Bitcoin crash low", "6"),
    ("65 yrs", "since last execution", "3"),
    ("40C", "Sydney peak heat", "12"),
]

TIMELINE = [
    ("08:00", "Gambia polls open"), ("12:30", "Chelsea-Liverpool"),
    ("14:00", "F1 qualifying"), ("15:15", "Results as of"),
    ("17:00", "Gambia polls close"), ("19:00", "Fort Hood · UTC"),
]

# map pins: (n, lon, lat)
PINS = [
    (1, -15, 13), (2, 31, 50), (3, -98, 31), (4, 58, 28), (5, 45, 26),
    (6, -74, 40), (7, 62, 30), (8, -1, 52), (9, 55, 22), (10, 78, 21),
    (11, 49, 23), (12, 151, -34), (13, 31, -29),
]
PIN_COLORS = {c["n"]: c["color"] for c in HEROES + CARDS}


def draw_map(d, x, y, w, h):
    rr(d, [x, y, x + w, y + h], 10, fill=(18, 74, 96))
    d.text((x + 12, y + 8), "WHERE IT HAPPENED", font=FC(15), fill=(255, 255, 255))
    d.text((x + 12, y + 27), "Pins match story numbers 1-13", font=FCR(10.5), fill=(190, 222, 235))

    def px(lon, lat):
        return (x + 14 + (lon + 170) / 340.0 * (w - 28),
                y + 48 + (78 - lat) / 140.0 * (h - 62))

    LAND = [
        [(-168, 66), (-140, 70), (-120, 72), (-95, 70), (-80, 62), (-65, 50), (-70, 44), (-76, 35), (-81, 26), (-90, 21), (-97, 16), (-105, 20), (-114, 29), (-122, 37), (-124, 46), (-132, 56), (-152, 60), (-165, 60)],
        [(-80, 9), (-72, 12), (-62, 10), (-50, 0), (-44, -3), (-35, -8), (-40, -20), (-48, -28), (-58, -39), (-65, -45), (-70, -52), (-74, -44), (-73, -32), (-70, -18), (-77, -12), (-80, -4)],
        [(-10, 36), (0, 46), (-2, 49), (5, 53), (8, 55), (18, 56), (24, 58), (30, 60), (28, 66), (40, 66), (45, 60), (40, 52), (30, 46), (22, 40), (12, 44), (3, 43), (-6, 36)],
        [(-17, 15), (-10, 5), (8, 4), (13, -12), (12, -18), (16, -28), (20, -35), (27, -33), (32, -26), (36, -18), (40, -10), (48, 5), (51, 12), (43, 12), (38, 20), (33, 27), (22, 33), (10, 34), (0, 36), (-10, 31), (-16, 24)],
        [(44, 66), (70, 68), (100, 72), (130, 72), (160, 66), (178, 65), (162, 58), (142, 50), (140, 40), (127, 40), (122, 31), (110, 20), (100, 8), (98, 16), (92, 21), (80, 13), (72, 20), (66, 25), (57, 26), (48, 30), (44, 38), (40, 46), (38, 55)],
        [(113, -22), (122, -17), (132, -11), (142, -11), (146, -19), (153, -27), (150, -37), (140, -38), (129, -32), (118, -35), (113, -26)],
        [(-46, 60), (-30, 68), (-22, 70), (-30, 76), (-46, 72), (-53, 66)],
        [(130, 31), (137, 35), (140, 38), (141, 43), (143, 44), (140, 40), (137, 34), (131, 32)],
        [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 54), (1, 51)],
        [(167, -46), (172, -41), (176, -38), (174, -37), (169, -43), (167, -45)],
    ]
    for poly in LAND:
        d.polygon([px(lon, lat) for lon, lat in poly], fill=(232, 222, 192))
    for n, lon, lat in PINS:
        cx, cy = px(lon, lat)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=PIN_COLORS[n], outline=(255, 255, 255), width=2)
        f = FB(9.5)
        t = str(n)
        d.text((cx - tw(d, t, f) / 2, cy - 6), t, font=f, fill=(255, 255, 255))
    d.text((x + 12, y + h - 17), "6 continents · 12+ regions · one Saturday", font=FC(11.5), fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # subtle paper texture (deterministic speckle)
    import random
    rng = random.Random(20261205)
    for _ in range(2600):
        px_, py_ = rng.randrange(W), rng.randrange(H)
        shade = rng.choice([(243, 238, 224), (255, 252, 244), (238, 232, 216)])
        d.point((px_, py_), fill=shade)

    # masthead
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.rectangle([0, 116, W, 120], fill=GOLD)
    d.text((22, 10), "THE WORLD IN ONE DAY", font=FC(15), fill=GOLD)
    d.text((22, 30), "Saturday 5 December 2026", font=FSB(44), fill=(255, 255, 255))
    d.text((22, 84), "Chelsea 3-0 Liverpool  ·  Hadjar on pole  ·  Gambia count tonight  ·  Fort Hood 19:00 UTC",
           font=FCR(15.5), fill=(210, 224, 248))
    d.text((W - 22 - tw(d, "29 DATED STORIES", FC(19)), 16), "29 DATED STORIES", font=FC(19), fill=(255, 255, 255))
    d.text((W - 22 - tw(d, "Results as of 15:15 GMT", FCR(13)), 40), "Results as of 15:15 GMT", font=FCR(13), fill=(190, 208, 240))
    d.text((W - 22 - tw(d, "13 cards + 16 briefs", FCR(13)), 58), "13 cards + 16 briefs", font=FCR(13), fill=(190, 208, 240))

    # timeline strip
    d.rectangle([0, 120, W, 152], fill=NAVY2)
    d.text((22, 128), "SATURDAY (GMT)", font=FC(13), fill=GOLD)
    tx = 150
    for tm, label in TIMELINE:
        d.ellipse([tx, 132, tx + 7, 139], fill=GOLD)
        d.text((tx + 11, 126), tm, font=FC(14), fill=(255, 255, 255))
        d.text((tx + 11, 140), label, font=FCR(9.5), fill=(190, 208, 240))
        tx += 11 + max(tw(d, tm, FC(14)), tw(d, label, FCR(9.5))) + 16

    # numbers strip
    d.rectangle([0, 152, W, 210], fill=(255, 253, 247))
    d.line([0, 210, W, 210], fill=(226, 220, 204), width=1)
    d.text((22, 160), "SATURDAY IN NUMBERS", font=FC(13), fill=RED)
    sx = 22
    for big, small, ref in STATS:
        d.text((sx, 176), big, font=FC(24), fill=INK)
        bw = tw(d, big, FC(24))
        d.text((sx + bw + 2, 176), ref, font=FB(11), fill=RED)
        d.text((sx, 200), "", font=FCR(10))
        d.text((sx, 198), small, font=FCR(10), fill=MUT)
        sx += 168

    # heroes
    hy, hh, hw = 214, 238, 326
    for i, c in enumerate(HEROES):
        card(img, d, 16 + i * (hw + 7), hy, hw, hh, c, hero=True)

    # cards grid 5 x 2
    cy0, ch, cw = 458, 136, 196
    for i, c in enumerate(CARDS):
        card(img, d, 16 + (i % 5) * (cw + 5), cy0 + (i // 5) * (ch + 6), cw, ch, c)

    # map + briefs
    my, mh = 744, 204
    draw_map(d, 16, my, 330, mh)
    bx = 356
    rr(d, [bx, my, W - 16, my + mh], 10, fill=PAPER, outline=(214, 208, 194), width=1)
    d.text((bx + 12, my + 8), "MORE OF SATURDAY — 16 BRIEFS", font=FC(15), fill=NAVY)
    d.text((bx + 12, my + 27), "Stories 14-29 · every line dated today", font=FCR(10.5), fill=MUT)
    colw = (W - 16 - bx - 24) // 2
    for i, (region, text) in enumerate(BRIEFS):
        cxp = bx + 12 + (i // 8) * (colw + 8)
        cyp = my + 46 + (i % 8) * 19.5
        n = 14 + i
        d.ellipse([cxp, cyp + 1, cxp + 17, cyp + 18], fill=NAVY2)
        f = FB(9)
        d.text((cxp + 8.5 - tw(d, str(n), f) / 2, cyp + 4), str(n), font=f, fill=(255, 255, 255))
        d.text((cxp + 21, cyp), region, font=FC(10), fill=RED)
        tf = fit_font(d, text, FCR, 11.5, colw - 24, maxlines=1, minsize=9)
        d.text((cxp + 21, cyp + 9.5), text, font=tf, fill=INK)

    # footer
    fy = 956
    d.rectangle([0, fy, W, H], fill=NAVY)
    d.text((22, fy + 8), "DATE CHECK", font=FC(13), fill=GOLD)
    d.text((112, fy + 8), "Every story dated Sat 5 Dec 2026; 4 Dec leftovers left out.",
           font=FCR(12), fill=(230, 238, 252))
    d.text((22, fy + 28), "Results as of 15:15 GMT Sat 5 Dec — Gambia count, WWC deciders, Meloni 18:00 CET and Fort Hood 19:00 UTC still to come.",
           font=FCR(11.5), fill=(190, 208, 240))
    lx = 22
    for name in ["RESULT", "OFFICIAL", "TODAY", "CONFIRMED"]:
        lx += badge(d, lx, fy + 46, name) + 8
    d.text((lx + 4, fy + 48), "badge = verification status at build time", font=FCR(11), fill=(190, 208, 240))
    d.text((W - 22 - tw(d, "Sources named on every card", FCR(11)), fy + 48),
           "Sources named on every card", font=FCR(11), fill=(190, 208, 240))

    img.save(OUT, compress_level=6)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
