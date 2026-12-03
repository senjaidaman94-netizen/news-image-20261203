# Build-time renderer for the news-image-20261203 entry.
#
# Generates entry.png (1024x1024, PNG) — a newspaper front page summing up
# the world's news of Thursday 3 December 2026 — from the hard-coded,
# source-checked stories in STORIES below. Uses Pillow + DejaVu fonts.
# This is a BUILD script only: the graded program is main.py (stdlib only),
# which copies the finished entry.png to /output/entry.png.
#
#   python3 render.py            # writes entry.png next to this file
#
# Deterministic: fixed layout, fixed pseudo-random seed, no network, no clock.

import math
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 28  # outer margin

PAPER = (247, 243, 234)
INK = (26, 26, 30)
NAVY = (18, 38, 66)
NAVY_DARK = (12, 26, 48)
RED = (176, 32, 32)
GOLD = (198, 154, 52)
GREY = (112, 109, 100)
BORDER = (203, 197, 186)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_BOLD = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0 - 1)
        draw.line([(x0, y), (x1, y)], fill=lerp(top, bottom, t))


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def starburst(draw, cx, cy, r_out, r_in, spikes, color):
    pts = []
    for i in range(spikes * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / spikes - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=color)


def star5(draw, cx, cy, r, color, rot=-math.pi / 2):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.382
        a = rot + math.pi * i / 5
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    draw.polygon(pts, fill=color)


# ---------------------------------------------------------------------------
# Illustrations (all drawn, no photos, no network)
# ---------------------------------------------------------------------------

def ill_kyiv(draw, x, y, w, h):
    rng = random.Random(20261203)
    vgrad(draw, (x, y, x + w, y + h), (16, 28, 51), (38, 74, 120))
    for _ in range(46):  # stars
        sx, sy = x + rng.randint(4, w - 4), y + rng.randint(4, int(h * 0.55))
        r = rng.choice([1, 1, 2])
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(235, 238, 245))
    # skyline silhouette
    base = y + h
    bx = x
    while bx < x + w:
        bw = rng.randint(34, 72)
        bh = rng.randint(int(h * 0.30), int(h * 0.62))
        draw.rectangle([bx, base - bh, min(bx + bw, x + w), base], fill=(10, 17, 32))
        for _ in range(bw * bh // 260):  # lit windows
            wx, wy = bx + rng.randint(4, max(5, bw - 6)), base - rng.randint(6, max(7, bh - 6))
            draw.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 205, 90))
        bx += bw + rng.randint(2, 8)
    # explosion + smoke over the skyline
    ex, ey = x + int(w * 0.72), y + int(h * 0.42)
    for r, c in ((46, (255, 140, 26)), (34, (255, 190, 60)), (22, (255, 222, 110))):
        starburst(draw, ex, ey, r, r * 0.45, 12, c)
    for (ox, oy, r) in ((-52, -34, 20), (-30, -48, 24), (-6, -40, 17), (30, -52, 19)):
        draw.ellipse([ex + ox - r, ey + oy - r, ex + ox + r, ey + oy + r], fill=(120, 122, 128))
        draw.ellipse([ex + ox - r + 5, ey + oy - r + 5, ex + ox + r - 4, ey + oy + r - 4], fill=(150, 152, 158))
    # small Ukrainian flag on a rooftop, left
    fx, fy = x + 26, y + int(h * 0.30)
    draw.rectangle([fx, fy, fx + 34, fy + 9], fill=(0, 91, 187))
    draw.rectangle([fx, fy + 9, fx + 34, fy + 18], fill=(255, 213, 0))


def ill_china_nk(draw, x, y, w, h):
    # left: China flag; right: North Korea flag; gold divider
    draw.rectangle([x, y, x + int(w * 0.55), y + h], fill=(222, 41, 16))
    star5(draw, x + 34, y + h // 2 - 8, 20, (255, 222, 0))
    for (ox, oy) in ((58, -24), (66, -8), (66, 10), (58, 24)):
        star5(draw, x + ox, y + h // 2 + oy, 7, (255, 222, 0))
    nx = x + int(w * 0.55)
    draw.rectangle([nx, y, x + w, y + h], fill=(2, 74, 151))
    draw.rectangle([nx, y + 8, x + w, y + h - 8], fill=(255, 255, 255))
    draw.rectangle([nx, y + 16, x + w, y + h - 16], fill=(237, 28, 36))
    cx, cy = nx + (w - int(w * 0.55)) // 2, y + h // 2
    draw.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(255, 255, 255))
    star5(draw, cx, cy, 10, (237, 28, 36))
    draw.rectangle([nx - 2, y, nx + 2, y + h], fill=GOLD)


def ill_nato(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (11, 42, 91), (16, 64, 138))
    cx, cy = x + w // 2, y + h // 2
    r = h // 2 - 4
    draw.ellipse([cx - r - 7, cy - r - 7, cx + r + 7, cy + r + 7], outline=(255, 255, 255), width=2)
    # NATO four-point compass star
    pts = []
    for i in range(8):
        rr = r if i % 2 == 0 else r * 0.28
        a = math.pi * i / 4 - math.pi / 2
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    draw.polygon(pts, fill=(255, 255, 255))
    draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(11, 42, 91))


def ill_israel(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (223, 233, 242), (245, 242, 233))
    base = y + h
    # Knesset-style building: stone block, columns, dome
    draw.rectangle([x + 52, base - 62, x + w - 52, base], fill=(232, 224, 204))
    draw.rectangle([x + 52, base - 62, x + w - 52, base - 54], fill=(198, 182, 140))
    for i in range(7):
        cx = x + 84 + i * 52
        draw.rectangle([cx - 7, base - 52, cx + 7, base], fill=(250, 246, 236))
    draw.pieslice([x + w // 2 - 46, base - 108, x + w // 2 + 46, base - 16], 180, 360, fill=(185, 160, 106))
    draw.rectangle([x + w // 2 - 46, base - 62, x + w // 2 + 46, base - 58], fill=(185, 160, 106))
    # Israeli flag on a pole
    px = x + w - 74
    draw.rectangle([px, base - 118, px + 3, base - 62], fill=(120, 118, 110))
    draw.rectangle([px + 3, base - 118, px + 43, base - 96], fill=(255, 255, 255))
    draw.rectangle([px + 3, base - 118, px + 43, base - 113], fill=(0, 56, 184))
    draw.rectangle([px + 3, base - 101, px + 43, base - 96], fill=(0, 56, 184))
    star5(draw, px + 23, base - 107, 7, (0, 56, 184))
    star5(draw, px + 23, base - 107, 7, (0, 56, 184), rot=math.pi / 2)
    # Star of David badge, left
    bx, by = x + 46, y + 34
    draw.ellipse([bx - 26, by - 26, bx + 26, by + 26], fill=(255, 255, 255), outline=(0, 56, 184), width=2)
    for rot in (-math.pi / 2, math.pi / 2):
        pts = []
        for i in range(3):
            a = rot + 2 * math.pi * i / 3
            pts.append((bx + 15 * math.cos(a), by + 15 * math.sin(a)))
        draw.polygon(pts, outline=(0, 56, 184), width=2)


def ill_hormuz(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + int(h * 0.45)), (246, 217, 160), (250, 238, 205))
    draw.ellipse([x + w - 92, y + 12, x + w - 44, y + 60], fill=(255, 214, 130))
    vgrad(draw, (x, y + int(h * 0.45), x + w, y + h), (20, 96, 143), (13, 62, 96))
    # tanker: dark hull, red waterline, container stacks, bridge tower
    base = y + int(h * 0.82)
    draw.polygon([(x + 30, base - 34), (x + w - 30, base - 34), (x + w - 58, base), (x + 58, base)],
                 fill=(31, 42, 54))
    draw.rectangle([x + 58, base - 6, x + w - 58, base], fill=(176, 32, 32))
    cols = [(204, 80, 40), (52, 140, 90), (222, 170, 40), (70, 110, 180)]
    for i in range(4):
        cx0 = x + 84 + i * 78
        for j, c in enumerate(cols):
            draw.rectangle([cx0, base - 34 - (j + 1) * 13, cx0 + 70, base - 34 - j * 13 - 2], fill=c)
    draw.rectangle([x + w - 118, base - 78, x + w - 84, base - 34], fill=(240, 240, 235))
    draw.rectangle([x + w - 118, base - 78, x + w - 84, base - 70], fill=(176, 32, 32))
    # explosion at the bow + waves
    ex, ey = x + int(w * 0.80), y + int(h * 0.42)
    for r, c in ((30, (255, 140, 26)), (21, (255, 190, 60)), (13, (255, 222, 110))):
        starburst(draw, ex, ey, r, r * 0.45, 10, c)
    for wx in range(x + 12, x + w - 12, 46):
        draw.arc([wx, base + 4, wx + 34, base + 18], 180, 360, fill=(255, 255, 255), width=2)


# ---------------------------------------------------------------------------
# Stories (verified 3 Dec 2026; see README.md for sources)
# ---------------------------------------------------------------------------

STORIES = [
    dict(tag="UKRAINE", color=RED,
         headline="KYIV UNDER FIRE",
         body="Russian missile and drone strikes kill at least 24 people across Ukraine "
              "\u2014 eight in Kyiv, six at a Kharkiv bus station \u2014 and damage the "
              "German embassy in the capital.",
         ill=ill_kyiv),
    dict(tag="CHINA", color=(176, 32, 32),
         headline="KIM MEETS XI IN BEIJING",
         body="Kim Jong Un meets Xi Jinping in Beijing on his first state visit "
              "to China.",
         ill=ill_china_nk),
    dict(tag="NATO", color=(11, 42, 91),
         headline="ALLIES SPLIT ON MISSILES",
         body="Allies split over downing Russian missiles; the US warns of "
              "\u201cunimaginable\u201d dangers.",
         ill=ill_nato),
    dict(tag="ISRAEL", color=(0, 56, 184),
         headline="EISENKOT NEARS NETANYAHU'S JOB",
         body="Gadi Eisenkot seals coalition deals and moves closer to replacing "
              "Netanyahu as PM, as Israeli troops demolish six West Bank settler "
              "outposts.",
         ill=ill_israel),
    dict(tag="STRAIT OF HORMUZ", color=(13, 62, 96),
         headline="TANKER HIT; US DROPS IRAN DEAL",
         body="An LNG carrier is hit by a projectile in the Strait of Hormuz, as "
              "President Trump says the US no longer seeks a deal with Iran.",
         ill=ill_hormuz),
]

ALSO = [
    ("BUFFETT TRIBUTES CONTINUE",
     "The \u201cOracle of Omaha\u201d, who died on Tuesday aged 96, is mourned around the world."),
    ("UAE QUITS SUDAN PEACE GROUP",
     "Abu Dhabi pulls out of the alliance trying to end Sudan's war."),
    ("SYRIA: US CLEARS MILITARY AID",
     "Trump approves defence assistance for Damascus."),
]


def panel(draw, x, y, w, h, story, ill_h, head_size, body_size, body_lines):
    draw.rectangle([x, y, x + w, y + h], fill=WHITE, outline=BORDER, width=1)
    story["ill"](draw, x + 1, y + 1, w - 2, ill_h)
    tx = x + 16
    ty = y + ill_h + 12
    tw = w - 32
    tag_f = font(SANS_BOLD, 15)
    draw.text((tx, ty), "  ".join(list(story["tag"])), font=tag_f, fill=story["color"])
    ty += 22
    head_f = font(SERIF_BOLD, head_size)
    for line in wrap(draw, story["headline"], head_f, tw):
        draw.text((tx, ty), line, font=head_f, fill=INK)
        ty += head_size + 5
    ty += 2
    body_f = font(SANS, body_size)
    lh = body_size + 6
    for line in wrap(draw, story["body"], body_f, tw)[:body_lines]:
        draw.text((tx, ty), line, font=body_f, fill=(52, 52, 56))
        ty += lh


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # ---- masthead ----
    title_f = font(SERIF_BOLD, 62)
    title = "THE WORLD TODAY"
    draw.text(((W - draw.textlength(title, font=title_f)) / 2, 26), title, font=title_f, fill=NAVY)
    date_f = font(SANS_BOLD, 23)
    date = "THURSDAY, 3 DECEMBER 2026"
    sub_f = font(SANS, 21)
    sub = "  \u2022  THE DAY'S WORLD NEWS IN ONE IMAGE"
    dw = draw.textlength(date, font=date_f)
    sw = draw.textlength(sub, font=sub_f)
    dx = (W - dw - sw) / 2
    draw.text((dx, 102), date, font=date_f, fill=RED)
    draw.text((dx + dw, 104), sub, font=sub_f, fill=INK)
    draw.rectangle([M, 140, W - M, 144], fill=RED)
    draw.rectangle([M, 148, W - M, 149], fill=INK)

    # ---- lead + right column ----
    panel(draw, M, 160, 592, 330, STORIES[0], ill_h=168, head_size=30, body_size=19, body_lines=3)
    panel(draw, 636, 160, 360, 158, STORIES[1], ill_h=44, head_size=20, body_size=15, body_lines=2)
    panel(draw, 636, 330, 360, 160, STORIES[2], ill_h=44, head_size=20, body_size=15, body_lines=2)

    # ---- bottom row ----
    panel(draw, M, 506, 474, 292, STORIES[3], ill_h=120, head_size=24, body_size=17, body_lines=3)
    panel(draw, 522, 506, 474, 292, STORIES[4], ill_h=120, head_size=24, body_size=17, body_lines=3)

    # ---- also today ----
    ax, ay, aw, ah = M, 814, 968, 118
    draw.rectangle([ax, ay, ax + aw, ay + ah], fill=WHITE, outline=BORDER, width=1)
    draw.rectangle([ax, ay, ax + aw, ay + 4], fill=NAVY)
    head_f = font(SANS_BOLD, 16)
    draw.text((ax + 16, ay + 14), "A L S O   T O D A Y", font=head_f, fill=NAVY)
    col_w = (aw - 32 - 2 * 24) // 3
    for i, (t, b) in enumerate(ALSO):
        cx = ax + 16 + i * (col_w + 24)
        if i:
            draw.line([(cx - 12, ay + 44), (cx - 12, ay + ah - 12)], fill=BORDER, width=1)
        tf = font(SANS_BOLD, 15)
        bf = font(SANS, 15)
        ty = ay + 42
        for line in wrap(draw, t, tf, col_w):
            draw.text((cx, ty), line, font=tf, fill=RED)
            ty += 20
        for line in wrap(draw, b, bf, col_w):
            draw.text((cx, ty), line, font=bf, fill=(52, 52, 56))
            ty += 20

    # ---- footer ----
    foot_f = font(SANS, 14)
    foot1 = ("Sources: Reuters  \u2022  Agence France-Presse  \u2022  Associated Press  \u2022  "
             "Berkshire Hathaway  \u2014  compiled 3 December 2026.")
    foot2 = "Events are those reported on 3 December 2026 unless dated."
    draw.text(((W - draw.textlength(foot1, font=foot_f)) / 2, 944), foot1, font=foot_f, fill=GREY)
    draw.text(((W - draw.textlength(foot2, font=foot_f)) / 2, 966), foot2, font=foot_f, fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
