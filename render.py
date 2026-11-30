# -*- coding: utf-8 -*-
"""Render the Sunday 29 November 2026 front page, FINAL edition, to entry.png.

Flat vector front page, drawn with Pillow from the story data in
stories.py. No clock, no randomness, no network: the same input always
produces the same bytes. Run: python3 render.py  (writes entry.png
and entry_300.png next to this file).
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
import stories

W, H = 1024, 1024
CREAM = (247, 241, 227)
PAPER = (255, 253, 246)
INK = (18, 35, 58)
RED = (140, 28, 22)
BRIGHT = (192, 39, 31)
GREY = (90, 90, 84)
SAND = (216, 205, 178)
SCENE_BG = (239, 230, 208)
GREEN = (30, 122, 52)
AMBER = (176, 125, 10)

LEVEL_COLOR = {
    "CONFIRMED": GREEN,
    "OFFICIAL": INK,
    "REPORTED": AMBER,
    "CLAIM": RED,
}


def font(name, size):
    return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
F_REG = lambda s: font("DejaVuSans.ttf", s)


def wrap(text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, lines, fnt, fill, leading):
    x, y = xy
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def label(draw, x, y, text, color, size=10):
    """Small filled credibility label."""
    fnt = F_BOLD(size)
    w = int(fnt.getlength(text)) + 12
    h = size + 8
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=color)
    draw.text((x + 6, y + 4), text, font=fnt, fill=(255, 255, 255))
    return w


def region_color(code):
    for _name, c, col in stories.REGIONS:
        if c == code:
            return col
    return INK


def hexcol(h):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16))


# --- coarse hand-drawn continent outlines, (lon, lat) -----------------------
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-75, 72), (-65, 60), (-55, 52), (-60, 47), (-70, 42), (-75, 35),
     (-80, 26), (-85, 20), (-90, 15), (-95, 18), (-105, 22), (-115, 30),
     (-125, 40), (-125, 50), (-140, 60), (-155, 58)],
    # South America
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-40, -10), (-35, -15),
     (-40, -25), (-50, -32), (-60, -38), (-65, -45), (-70, -52), (-72, -40),
     (-73, -30), (-75, -20), (-78, -10), (-80, 0)],
    # Africa
    [(-18, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (40, 20), (43, 12), (48, 10), (51, 12), (43, 0), (40, -10), (35, -18),
     (30, -28), (20, -35), (15, -28), (12, -18), (10, -5), (8, 4), (-8, 5),
     (-15, 10)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70),
     (15, 68), (10, 64), (5, 60), (0, 55), (-5, 50), (-10, 43)],
    # Asia
    [(30, 62), (40, 68), (55, 70), (70, 72), (90, 75), (110, 76), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (158, 50),
     (142, 45), (140, 40), (135, 35), (128, 33), (122, 30), (120, 25),
     (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 10),
     (75, 8), (72, 20), (68, 25), (62, 25), (59, 20), (56, 16), (52, 14),
     (48, 13), (44, 14), (42, 18), (41, 24), (39, 28), (38, 30), (43, 28),
     (40, 32), (35, 36), (30, 36), (30, 42), (28, 45),
     (30, 50)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32),
     (137, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (136, -12), (132, -11),
     (126, -14), (122, -17), (118, -20)],
]

# Simplified Europe landmass for the inset, in lon/lat. The mainland has
# a Mediterranean south coast so it fills as land, and its east edge runs
# to lon 33 so Kyiv sits on land; Britain is separate.
INSET_EUROPE = [
    [(-9, 37), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (33, 62), (33, 60),
     (31, 55), (33, 50), (30, 45), (23, 40), (19, 42),
     (16, 40), (15, 38), (12, 42), (8, 44), (3, 42), (0, 39), (-2, 37)],
    [(-5, 50), (-2, 50), (0, 51), (1, 53), (-1, 57), (-3, 58), (-5, 57),
     (-5, 53)],
]


def project(lon, lat, box):
    x0, y0, w, h = box
    x = x0 + (lon + 170.0) / 360.0 * w
    y = y0 + (78.0 - lat) / 136.0 * h
    return x, y


def inset_project(lon, lat):
    # Europe lon -12..33, lat 35..71 into the inset box (252, 806, 132, 110).
    x = 252 + (lon + 12.0) / 45.0 * 132
    y = 806 + (71.0 - lat) / 36.0 * 110
    return x, y


def draw_scene(draw, scene, x0, y0, w, h, stat):
    """Flat vector scene for a big card, with a red data banner at its foot.
    The scene area above the banner is h-18 tall.
    """
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=SCENE_BG)
    top = h - 18  # scene drawing height above the banner
    if scene == "seats":
        # Seat arc: semicircle of the 350 Congress seats, wedges in the
        # order PP / VOX / PSOE / UPN / OTH, left to right across the arc.
        # r=40, centred with the "186" text as one group (arc x0+53..x0+133,
        # text to x0+263: 53 px margins each side of the 316 px scene).
        cx, cy, r = x0 + 93, y0 + top, 40
        draw.rectangle([x0, y0, x0 + w, y0 + top], fill=PAPER)
        ang = 180.0
        for _lab, seats, col in stories.SEATS:
            sweep = seats / 350.0 * 180.0
            draw.pieslice([cx - r, cy - r, cx + r, cy + r],
                          start=ang, end=ang + sweep, fill=hexcol(col))
            ang += sweep
        draw.arc([cx - r, cy - r, cx + r, cy + r], start=180, end=360,
                 fill=INK, width=1)
        draw.line([cx - r, cy, cx + r, cy], fill=INK, width=1)
        d186 = F_BOLD(28)
        draw.text((x0 + 143, y0 + 2), "186", font=d186, fill=RED)
        w186 = d186.getlength("186")
        draw.text((x0 + 143 + w186 + 6, y0 + 12), "OF 350",
                  font=F_BOLD(14), fill=INK)
        draw.text((x0 + 143, y0 + top - 12), "176 TO GOVERN",
                  font=F_REG(10), fill=INK)
    elif scene == "tanker":
        draw.rectangle([x0, y0, x0 + w, y0 + top], fill=(30, 42, 66))
        draw.ellipse([x0 + w - 52, y0 + 4, x0 + w - 30, y0 + 26],
                     fill=(247, 241, 227))
        draw.rectangle([x0, y0 + top - 16, x0 + w, y0 + top],
                       fill=(16, 42, 67))
        # Tanker: black hull, red containers, white bridge tower.
        hx, hy = x0 + 30, y0 + top - 22
        draw.polygon([(hx, hy + 6), (hx + 180, hy + 6), (hx + 168, hy + 16),
                      (hx + 12, hy + 16)], fill=(12, 12, 12))
        for i, cc in enumerate([(192, 39, 31), (247, 196, 0), (192, 39, 31)]):
            draw.rectangle([hx + 24 + i * 34, hy - 8, hx + 54 + i * 34, hy + 6],
                           fill=cc)
        draw.rectangle([hx + 150, hy - 16, hx + 168, hy + 6], fill=PAPER)
        # Three mines in the water ahead of the ship.
        for mx in (x0 + 232, x0 + 256, x0 + 280):
            draw.ellipse([mx - 4, y0 + top - 10, mx + 4, y0 + top - 2],
                         outline=(247, 241, 227), width=1)
            draw.line([mx - 6, y0 + top - 6, mx + 6, y0 + top - 6],
                      fill=(247, 241, 227), width=1)
            draw.line([mx, y0 + top - 12, mx, y0 + top],
                      fill=(247, 241, 227), width=1)
    elif scene == "ceasefire":
        draw.rectangle([x0, y0, x0 + w, y0 + top], fill=(24, 32, 64))
        for sx, sy in [(28, 6), (90, 12), (150, 5), (210, 10), (268, 6),
                       (60, 18), (180, 16), (240, 18), (120, 9)]:
            draw.ellipse([x0 + sx, y0 + sy, x0 + sx + 2, y0 + sy + 2],
                         fill=(255, 255, 255))
        draw.ellipse([x0 + w - 46, y0 + 2, x0 + w - 24, y0 + 24],
                     fill=(247, 241, 227))
        draw.ellipse([x0 + w - 40, y0 + 0, x0 + w - 18, y0 + 22],
                     fill=(24, 32, 64))
        # Skyline with lit windows, and a white flag on a pole.
        for bx, bw, bh in [(8, 34, 18), (48, 26, 26), (80, 40, 14),
                           (126, 30, 22), (162, 36, 16), (204, 30, 24),
                           (240, 34, 18), (280, 28, 20)]:
            draw.rectangle([x0 + bx, y0 + top - bh, x0 + bx + bw, y0 + top],
                           fill=(10, 14, 30))
            for wx in range(bx + 6, bx + bw - 4, 10):
                for wy in range(top - bh + 4, top - 4, 8):
                    draw.rectangle([x0 + wx, y0 + wy, x0 + wx + 3, y0 + wy + 3],
                                   fill=(247, 196, 0))
        draw.line([x0 + 150, y0 + 4, x0 + 150, y0 + top - 22],
                  fill=(255, 255, 255), width=2)
        draw.polygon([(x0 + 150, y0 + 4), (x0 + 172, y0 + 9),
                      (x0 + 150, y0 + 14)], fill=(255, 255, 255))
    # Red data banner across the foot of the scene.
    bh = 18
    draw.rectangle([x0, y0 + h - bh, x0 + w, y0 + h], fill=RED)
    sf = F_BOLD(12)
    draw.text((x0 + (w - sf.getlength(stat)) / 2, y0 + h - bh + 3),
              stat, font=sf, fill=(255, 255, 255))


def draw_mini_scene(draw, scene, x0, y0, w, h):
    """Flat 2-3 colour strip at the top of a small card."""
    if scene == "chess":
        sq = 12
        for i in range(w // sq + 1):
            for j in range(2):
                c = INK if (i + j) % 2 == 0 else PAPER
                draw.rectangle([x0 + i * sq, y0 + j * (h // 2),
                                x0 + (i + 1) * sq, y0 + (j + 1) * (h // 2)],
                               fill=c)
    elif scene == "tennis":
        draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(46, 110, 70))
        draw.ellipse([x0 + w // 2 - 9, y0 + 1, x0 + w // 2 + 9, y0 + 19],
                     fill=(210, 230, 60))
        draw.arc([x0 + w // 2 - 9, y0 + 1, x0 + w // 2 + 9, y0 + 19],
                 start=60, end=300, fill=PAPER, width=2)
    elif scene == "arsenal":
        draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(192, 39, 31))
        draw.rectangle([x0 + w // 2 - 14, y0, x0 + w // 2 + 14, y0 + h],
                       fill=PAPER)
        draw.ellipse([x0 + w // 2 - 8, y0 + 2, x0 + w // 2 + 8, y0 + 18],
                     fill=(255, 255, 255), outline=INK)
    elif scene == "everton":
        draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(0, 90, 160))
        draw.rectangle([x0, y0 + 8, x0 + w, y0 + 13], fill=(255, 255, 255))
    elif scene == "cross":
        draw.rectangle([x0, y0, x0 + w, y0 + h], fill=PAPER)
        cx = x0 + w // 2
        draw.rectangle([cx - 3, y0 + 1, cx + 3, y0 + h - 1], fill=RED)
        draw.rectangle([cx - 9, y0 + 7, cx + 9, y0 + 13], fill=RED)
    elif scene == "swiss":
        draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(192, 39, 31))
        cx = x0 + w // 2
        draw.rectangle([cx - 3, y0 + 2, cx + 3, y0 + h - 2], fill=(255, 255, 255))
        draw.rectangle([cx - 9, y0 + 7, cx + 9, y0 + 13],
                       fill=(255, 255, 255))
    elif scene == "ecuador":
        draw.rectangle([x0, y0, x0 + w, y0 + 10], fill=(247, 196, 0))
        draw.rectangle([x0, y0 + 10, x0 + w, y0 + 16], fill=(0, 90, 160))
        draw.rectangle([x0, y0 + 16, x0 + w, y0 + h], fill=(192, 39, 31))
    elif scene == "chequer":
        for i in range(16):
            c = PAPER if i % 2 == 0 else INK
            draw.rectangle([x0 + i * 15, y0, x0 + (i + 1) * 15, y0 + 10],
                           fill=c)
            c2 = INK if i % 2 == 0 else PAPER
            draw.rectangle([x0 + i * 15, y0 + 10, x0 + (i + 1) * 15, y0 + h],
                           fill=c2)
    elif scene == "exam":
        draw.rectangle([x0, y0, x0 + w, y0 + h], fill=PAPER)
        for ly in (4, 9, 14):
            draw.line([x0 + 8, y0 + ly, x0 + w - 40, y0 + ly],
                      fill=(160, 160, 160), width=1)
        draw.ellipse([x0 + w - 32, y0 + 2, x0 + w - 14, y0 + 19],
                     outline=RED, width=2)
    elif scene == "turf":
        draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(46, 110, 70))
        draw.line([x0 + w - 60, y0 + h, x0 + w - 20, y0], fill=(255, 255, 255),
                  width=2)
        draw.ellipse([x0 + 30, y0 + 8, x0 + 62, y0 + 18], fill=(90, 60, 30))
        draw.ellipse([x0 + 58, y0 + 4, x0 + 68, y0 + 12], fill=(90, 60, 30))
    elif scene == "plane":
        draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(135, 190, 230))
        draw.ellipse([x0 + 12, y0 + 3, x0 + 34, y0 + 9], fill=(255, 255, 255))
        draw.ellipse([x0 + 190, y0 + 12, x0 + 214, y0 + 18],
                     fill=(255, 255, 255))
        px, py = x0 + 100, y0 + 10
        draw.polygon([(px, py), (px + 46, py - 2), (px + 58, py + 2),
                      (px + 46, py + 6), (px, py + 6)], fill=(255, 255, 255))
        draw.polygon([(px + 20, py - 2), (px + 30, py - 9), (px + 38, py - 2)],
                     fill=(255, 255, 255))
    elif scene == "gaza":
        draw.rectangle([x0, y0, x0 + w, y0 + 7], fill=(135, 190, 230))
        draw.rectangle([x0, y0 + 7, x0 + w, y0 + h], fill=(216, 205, 178))
        for bx, bw, bh in [(14, 26, 10), (48, 20, 13), (76, 30, 8),
                           (150, 24, 12), (182, 28, 9), (214, 18, 13)]:
            draw.rectangle([x0 + bx, y0 + h - bh, x0 + bx + bw, y0 + h],
                           fill=(255, 253, 246), outline=INK)


def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    total = (len(stories.BIG) + len(stories.SMALL) + len(stories.BRIEFS))
    region_counts = {}
    for card in stories.BIG + stories.SMALL:
        region_counts[card["region"]] = region_counts.get(card["region"], 0) + 1
    for brief in stories.BRIEFS:
        region_counts[brief["region"]] = region_counts.get(brief["region"], 0) + 1
    n_regions = len([c for c in region_counts if region_counts[c] > 0])

    # Masthead.
    d.text((24, 12), "THE WORLD IN ONE DAY", font=F_BOLD(13), fill=INK)
    right = ("40 STORIES · %d REGIONS · 15 DRAWN SCENES · SUN 29 NOV 2026"
             % n_regions)
    d.text((1000 - F_BOLD(13).getlength(right), 12), right,
           font=F_BOLD(13), fill=INK)
    d.line([24, 32, 1000, 32], fill=INK, width=2)

    # Date title.
    d.text((24, 36), "Sunday 29 November 2026", font=F_SERIF(56), fill=INK)

    # Red sub-headline + final-edition stamp.
    d.text((24, 98),
           "SPAIN'S RIGHT WINS 186 · IRAN CLAIMS 3 TANKERS HIT · "
           "ZELENSKY OFFERS CEASEFIRE",
           font=F_BOLD(16), fill=RED)
    d.rounded_rectangle([820, 92, 994, 122], radius=3, fill=PAPER,
                        outline=RED, width=2)
    stamp = stories.EDITION
    stf = F_BOLD(18)
    d.text((820 + (174 - stf.getlength(stamp)) / 2, 98), stamp, font=stf,
           fill=RED)

    # Press line.
    press = ("PRESS TIME %s · 29 NOVEMBER HAS ENDED EVERYWHERE — "
             "ALL RESULTS INSIDE" % stories.PRESS_TIME)
    d.text((24, 126), press, font=F_BOLD(12), fill=GREY)

    # KPI strip.
    kx, ky, kw, kh, kgap = 24, 142, 159, 48, 4
    for i, (num, lab) in enumerate(stories.KPI):
        x = kx + i * (kw + kgap)
        d.rectangle([x, ky, x + kw, ky + kh], fill=PAPER, outline=INK)
        d.text((x + 8, ky + 4), num, font=F_BOLD(24), fill=RED)
        for j, line in enumerate(wrap(lab, F_REG(11), kw - 16)):
            d.text((x + 8, ky + 30 + j * 12), line, font=F_REG(11), fill=INK)

    # Region bar. Segments are proportional to counts; the last segment
    # absorbs rounding so the bar is exactly 976 px wide.
    rx, ry, rh = 24, 196, 20
    counts = region_counts
    segs = []
    used = 0
    items = [(name, code, col, counts.get(code, 0))
             for name, code, col in stories.REGIONS]
    for k, (name, code, col, n) in enumerate(items):
        if n == 0:
            continue
        if k == len(items) - 1 or all(c[3] == 0 for c in items[k + 1:]):
            seg = 976 - used
        else:
            seg = int(round(976 * n / total))
        segs.append((name, code, col, n, seg))
        used += seg
    x = rx
    for name, code, col, n, seg in segs:
        d.rectangle([x, ry, x + seg - 2, ry + rh], fill=hexcol(col))
        full = "%s %d" % (name, n)
        short = "%s %d" % (code, n)
        if seg - 2 > F_BOLD(12).getlength(full) + 10:
            # Labels are centred in their segment, so a wide segment
            # does not leave a large empty block after the text.
            d.text((x + (seg - 2 - F_BOLD(12).getlength(full)) / 2, ry + 4),
                   full, font=F_BOLD(12), fill=(255, 255, 255))
        elif seg - 2 > F_BOLD(11).getlength(full) + 10:
            d.text((x + (seg - 2 - F_BOLD(11).getlength(full)) / 2, ry + 4),
                   full, font=F_BOLD(11), fill=(255, 255, 255))
        elif seg - 2 > F_BOLD(10).getlength(short) + 8:
            d.text((x + (seg - 2 - F_BOLD(10).getlength(short)) / 2, ry + 5),
                   short, font=F_BOLD(10), fill=(255, 255, 255))
        elif seg - 2 >= F_BOLD(7).getlength(code):
            # Too narrow for "CODE n" on one line: stack the code over
            # the number so the bar's visible numbers still sum to 40.
            # 7 pt code leaves a 1 px gap to the segment edge on a
            # 24 px segment.
            cf = F_BOLD(7)
            d.text((x + (seg - 2 - cf.getlength(code)) / 2, ry + 2), code,
                   font=cf, fill=(255, 255, 255))
            nf = F_BOLD(7)
            d.text((x + (seg - 2 - nf.getlength(str(n))) / 2, ry + 11),
                   str(n), font=nf, fill=(255, 255, 255))
        else:
            num = str(n)
            nf = F_BOLD(10)
            d.text((x + (seg - 2 - nf.getlength(num)) / 2, ry + 5), num,
                   font=nf, fill=(255, 255, 255))
        x += seg

    # UTC timeline with a 00/06/12/18/24 scale. Node dots sit on the
    # axis; times below it in two staggered rows (the dots at 13:30/14:00,
    # 16:00/16:30 and 18:40/19:00 are only 14-20 px apart, so one row of
    # times would collide); node labels in two staggered rows, past tense.
    # Time rows are 15 px apart (250/265): the 11 pt time ink is 8 px
    # tall, so adjacent time labels have a 7 px vertical ink gap and no
    # longer read as one block.
    ty = 220
    d.text((24, ty), "UTC  \u2014  SUNDAY 29 NOVEMBER",
           font=F_BOLD(12), fill=INK)
    for hh in (0, 6, 12, 18, 24):
        sx = 24 + hh / 24.0 * 976
        d.line([sx, 240, sx, 244], fill=GREY, width=1)
        lab = "%02d" % hh
        lf = F_REG(9)
        if hh == 0:
            lx = sx
        elif hh == 24:
            lx = sx - lf.getlength(lab)
        else:
            lx = sx - lf.getlength(lab) / 2
        ly = 228 if hh == 12 else 232
        d.text((lx, ly), lab, font=lf, fill=GREY)
    d.line([24, 244, 1000, 244], fill=INK, width=2)
    # Row-1 time spans, so row-0 labels can dodge them: the two label
    # rows are only 14 px apart, and a row-0 label must not touch a
    # row-1 time drawn just above it.
    row1_times = []
    for i, (t, _lab) in enumerate(stories.TIMELINE):
        if i % 2 == 1:
            hh, mm = int(t[:2]), int(t[3:5])
            cx = 24 + (hh + mm / 60.0) / 24.0 * 976
            w = F_BOLD(11).getlength(t)
            row1_times.append((cx - w / 2, cx + w / 2))
    for i, (t, lab) in enumerate(stories.TIMELINE):
        hh, mm = int(t[:2]), int(t[3:5])
        cx = 24 + (hh + mm / 60.0) / 24.0 * 976
        d.ellipse([cx - 5, 239, cx + 5, 249], fill=RED)
        tf = F_BOLD(11)
        ty2 = 250 if i % 2 == 0 else 265
        d.text((cx - tf.getlength(t) / 2, ty2), t, font=tf, fill=RED)
        lf = F_REG(9)
        ly = 274 if i % 2 == 0 else 288
        lx = cx - lf.getlength(lab) / 2
        if i % 2 == 0:
            for t0, t1 in row1_times:
                if lx < t1 and lx + lf.getlength(lab) > t0:
                    lx = t0 - 2 - lf.getlength(lab)
        d.text((lx, ly), lab, font=lf, fill=INK)

    # Big cards.
    by, bh, bw, bgap = 302, 184, 318, 11
    for i, card in enumerate(stories.BIG):
        x = 24 + i * (bw + bgap)
        d.rectangle([x, by, x + bw, by + bh], fill=PAPER, outline=INK)
        draw_scene(d, card["scene"], x + 1, by + 1, bw - 2, 62, card["stat"])
        d.text((x + 10, by + 65), card["kicker"], font=F_BOLD(11), fill=RED)
        label(d, x + bw - 92, by + 66, card["level"],
              LEVEL_COLOR[card["level"]], size=9)
        hlines = wrap(card["headline"], F_BOLD(20), bw - 20)
        # Centre a one-line headline in the two-line headline zone so
        # it does not sit high with a gap above the body. Two-line
        # headlines start at by+76: their ink ends at by+118, 10 px
        # above the body ink (by+128), matching the one-line gap
        # (16 px); the kicker sits at by+65 so its ink (ends by+76)
        # clears the two-line headline ink (starts by+80) by 4 px.
        hy = by + 76 + (2 - len(hlines)) * 17
        y = draw_wrapped(d, (x + 10, hy), hlines,
                         F_BOLD(20), INK, 23)
        draw_wrapped(d, (x + 10, by + 126),
                     wrap(card["text"], F_REG(12), bw - 20)[:2],
                     F_REG(12), INK, 13)
        d.text((x + 10, by + 155), card["why"], font=F_BOLD(10), fill=INK)
        d.text((x + 10, by + 169), card["source"], font=F_REG(9),
               fill=GREY)

    # Small cards: 4 across, 3 rows. Each has a mini scene strip, a
    # region-coloured banner bar with the level label, a one-line
    # headline, a two-line body and a source line.
    sy, sh, sw, sgap, srow = 490, 94, 238, 8, 6
    for i, card in enumerate(stories.SMALL):
        col, row = i % 4, i // 4
        x = 24 + col * (sw + sgap)
        y = sy + row * (sh + srow)
        d.rectangle([x, y, x + sw, y + sh], fill=PAPER, outline=INK)
        draw_mini_scene(d, card["scene"], x + 1, y + 1, sw - 2, 21)
        num = str(card["n"])
        nf = F_BOLD(10)
        d.ellipse([x + 4, y + 4, x + 20, y + 20], fill=RED, outline=PAPER)
        d.text((x + 12 - nf.getlength(num) / 2, y + 6), num, font=nf,
               fill=(255, 255, 255))
        d.rectangle([x + 1, y + 23, x + sw - 1, y + 38],
                    fill=region_color(card["region"]))
        d.text((x + 8, y + 26), card["banner"], font=F_BOLD(11),
               fill=(255, 255, 255))
        label(d, x + sw - 76, y + 25, card["level"],
              LEVEL_COLOR[card["level"]], size=8)
        d.text((x + 8, y + 40),
               card["headline"], font=F_BOLD(13), fill=INK)
        draw_wrapped(d, (x + 8, y + 54),
                     wrap(card["text"], F_REG(11), sw - 16)[:2],
                     F_REG(11), INK, 13)
        d.text((x + 8, y + 80), card["source"], font=F_REG(9), fill=GREY)

    # Bottom zone: map left, briefs right. Headers at y=785 in 11 pt:
    # their ink (788-796) clears the small cards' bottom edge (784) by
    # 4 px and the first brief row's ink (798) by 2 px. Moving them to
    # 786+ would touch the briefs, so 785 is the furthest down they go.
    d.text((24, 785), "THE WORLD  ·  WHERE THE STORIES SIT",
           font=F_BOLD(11), fill=INK)
    d.text((400, 785), "ALSO TODAY  ·  25 BRIEFS  ·  ALL 29 NOVEMBER",
           font=F_BOLD(11), fill=INK)
    map_box = (24, 802, 226, 120)
    d.rectangle([24, 802, 384, 922], fill=PAPER, outline=INK)
    for poly in CONTINENTS:
        pts = [project(lon, lat, map_box) for lon, lat in poly]
        pts = [(min(max(x, 24), 250), min(max(y, 802), 922))
               for x, y in pts]
        d.polygon(pts, fill=SAND, outline=INK)
    # Europe is too crowded for its dots at this scale, so they live in
    # the inset at the right of the map; the box marks Europe on the
    # world map. Its right edge stops at 142 so it clears the Gaza dot
    # (left edge 144.4); shifting it left 4 px would still leave a
    # 1.6 px overlap. The box is a plain rectangle: the round-7 L-shaped
    # extension (a top strip reaching lon 33.1 so Kyiv sat inside it)
    # read in the round-8 review as a notch cut to dodge the Gaza dot,
    # so it was reverted. Trade-off, recorded: Kyiv (30.5E) sits outside
    # the locator; the box marks the inset's core (western/central
    # Europe), and the Gaza clearance (round-6 P2-3) is the hard
    # constraint — the box must not be extended toward Gaza again.
    d.rectangle([124, 809, 142, 839], outline=INK, width=1)
    placed = []
    # Gaza (15) is placed first at its true position, so the
    # anti-collision offsets push other dots away from it instead
    # of pushing Gaza west into the Sahara. Hormuz (2) and Lusail (11)
    # are not placed here at all: their true points are 3.6 px apart,
    # so any 18 px offset throws them into the wrong country; they
    # live in the Gulf inset below.
    non_eu = [c for c in stories.BIG + stories.SMALL
              if c["region"] not in ("WEU", "EEU") and c["n"] not in (2, 11)]
    for card in sorted(non_eu, key=lambda c: 0 if c["n"] == 15 else 1):
        px, py = project(card["lon"], card["lat"], map_box)
        # (12, -1) is tried first: Tokyo's true point is only 15.1 px
        # from Beijing's, so it needs a nudge. (12, -1) lands at
        # (230.4, 838.3) in the sea east of Honshu, 26.8 px from Beijing;
        # the whole r=8 circle clears the coast by 2.8 px (min distance
        # from the centre to any continent segment is 10.8 px) and the
        # leader from the true point shows 4.0 px. The earlier offsets
        # (6, -4) and (10, -6) failed the whole-circle test: their top
        # points sit on the Russian Far East coast (min segment distance
        # 5.5 px < 8).
        for ox, oy in [(0, 0), (12, -1), (17, -12), (17, 12),
                       (-17, -12), (-17, 12)]:
            if all((px + ox - qx) ** 2 + (py + oy - qy) ** 2 > 18 ** 2
                   for qx, qy in placed):
                px, py = px + ox, py + oy
                break
        tx, ty = project(card["lon"], card["lat"], map_box)
        if (px, py) != (tx, ty):
            d.line([tx, ty, px, py], fill=INK, width=2)
        placed.append((px, py))
        d.ellipse([px - 8, py - 8, px + 8, py + 8],
                  fill=region_color(card["region"]), outline=PAPER)
        num = str(card["n"])
        nf = F_BOLD(10)
        d.text((px - nf.getlength(num) / 2, py - 7), num, font=nf,
               fill=(255, 255, 255))
    # Europe inset: redesigned — wider box, 2 px leaders, dots on land,
    # minimum pairwise distance 14.9 px (see stories.INSET_POS).
    d.rectangle([252, 806, 384, 916], fill=PAPER, outline=INK)
    d.text((256, 810), "EUROPE", font=F_BOLD(10), fill=INK)
    for poly in INSET_EUROPE:
        pts = [inset_project(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=SAND, outline=INK)
    for card in stories.BIG + stories.SMALL:
        if card["region"] not in ("WEU", "EEU"):
            continue
        px, py = stories.INSET_POS[card["n"]]
        ax, ay = stories.INSET_ANCHOR[card["n"]]
        if (px, py) != (ax, ay):
            d.line([ax, ay, px, py], fill=INK, width=2)
    for card in stories.BIG + stories.SMALL:
        if card["region"] not in ("WEU", "EEU"):
            continue
        px, py = stories.INSET_POS[card["n"]]
        d.ellipse([px - 6, py - 6, px + 6, py + 6],
                  fill=region_color(card["region"]), outline=PAPER)
        num = str(card["n"])
        nf = F_BOLD(9)
        d.text((px - nf.getlength(num) / 2, py - 6), num, font=nf,
               fill=(255, 255, 255))
    # Gulf inset: Hormuz (2) and Lusail (11) at their true positions in
    # the magnified box (lon 47..61, lat 23..31), so both sit in the
    # Gulf instead of the wrong country. The box sits in the empty
    # South Pacific water at the foot of the map; the footer says the
    # Gulf dots are in the inset.
    gx0, gy0, gw, gh = stories.GULF_BOX
    d.rectangle([gx0, gy0, gx0 + gw, gy0 + gh], fill=SAND, outline=INK)
    # Gulf sea channel on the sand landmass, so the strait reads. The
    # band is ~1.8 deg wide so the white wedge stays visible around
    # dot 2; Hormuz (56.5E, 26.6N) sits inside the band, Lusail
    # (51.5E, 25.4N) sits on the sand below it.
    chan = [(47, 29.4), (50, 29.9), (52, 29.4), (54, 28.4), (56, 27.4),
            (58, 26.4), (59, 26.0), (59, 24.6), (58, 24.6), (56, 25.6),
            (54, 26.6), (52, 27.6), (50, 28.1), (47, 27.8)]
    cpts = [(gx0 + (lo - 47) / 14.0 * gw, gy0 + (31 - la) / 8.0 * gh)
            for lo, la in chan]
    d.polygon(cpts, fill=PAPER)
    # Label in the top-right corner at 7 pt, so it cannot press the
    # white channel: the channel's top edge at x=55 is y 894.8, the
    # label ink ends at y 891. Dots are r=7 with 7 pt numbers, so "11"
    # (9.8 px wide) no longer fills its 14 px dot.
    d.text((gx0 + 29, gy0 + 2), "GULF", font=F_BOLD(7), fill=INK)
    for card in stories.BIG + stories.SMALL:
        if card["n"] not in (2, 11):
            continue
        px = gx0 + (card["lon"] - 47) / 14.0 * gw
        py = gy0 + (31 - card["lat"]) / 8.0 * gh
        d.ellipse([px - 7, py - 7, px + 7, py + 7],
                  fill=region_color(card["region"]), outline=PAPER)
        num = str(card["n"])
        nf = F_BOLD(7)
        d.text((px - nf.getlength(num) / 2, py - 6), num, font=nf,
               fill=(255, 255, 255))
    # Map legend, two lines under the map.
    leg1 = "  ".join("%d %s" % (n, name)
                     for n, name in stories.MAP_LEGEND[:7])
    leg2 = "  ".join("%d %s" % (n, name)
                     for n, name in stories.MAP_LEGEND[7:])
    d.text((24, 924), leg1, font=F_REG(8), fill=INK)
    d.text((24, 935), leg2, font=F_REG(8), fill=INK)

    # Briefs: two columns, one line each, numbered on from the cards.
    for i, brief in enumerate(stories.BRIEFS):
        col = i % 2
        row = i // 2
        x = 400 + col * 300
        y = 797 + row * 11
        d.ellipse([x, y + 2, x + 6, y + 8],
                  fill=region_color(brief["region"]))
        ntxt = "%d" % brief["n"]
        nf = F_BOLD(9)
        d.text((x + 10, y), ntxt, font=nf, fill=RED)
        tx = x + 10 + nf.getlength(ntxt) + 4
        tf = F_REG(9)
        d.text((tx, y), brief["text"], font=tf, fill=INK)
        stxt = " — " + brief["src"]
        d.text((tx + tf.getlength(brief["text"]), y), stxt, font=tf,
               fill=GREY)

    # DATE CHECK box, three columns. Its bottom edge is 996 so the
    # footer line at 997 starts 3 px below the box's bottom border.
    d.rectangle([24, 948, 1000, 996], outline=RED, width=2)
    d.text((34, 949), "DATE CHECK \u2014 NOT 29 NOVEMBER: THESE STORIES ARE "
                      "FROM OTHER DAYS",
           font=F_BOLD(11), fill=RED)
    d.text((1000 - F_REG(9).getlength(
        "Scores and counts as known at the end of 29 Nov") - 10, 951),
        "Scores and counts as known at the end of 29 Nov",
        font=F_REG(9), fill=GREY)
    for i, (when, text) in enumerate(stories.DATE_CHECK):
        col = i // 3
        row = i % 3
        x = 34 + col * 320
        yy = 961 + row * 10
        d.text((x, yy), when, font=F_BOLD(9), fill=RED)
        d.text((x + 52, yy), text, font=F_REG(9), fill=INK)

    # Footer. Lines at 997/1008: the second line's ink ends at 1019,
    # 5 px above the canvas bottom (1024).
    d.text((24, 997), "HOW SURE:  CONFIRMED = two or more outlets  \u00b7  "
                       "OFFICIAL = on the record  \u00b7  REPORTED = one wire "
                       "or outlet  \u00b7  CLAIM = one side's account",
           font=F_REG(9), fill=GREY)
    regions_line = "  ·  ".join(
        "%s %d" % (code, counts.get(code, 0))
        for _name, code, _col in stories.REGIONS)
    d.text((24, 1008), "REGIONS: " + regions_line + "  —  Times are UTC  ·  "
                       "Map dots match the cards; "
                       "Europe and Gulf dots are in the insets.",
           font=F_REG(9), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    small = img.resize((300, 300), Image.LANCZOS)
    small.save(os.path.join(HERE, "entry_300.png"), optimize=True)
    print("wrote %s" % out)


if __name__ == "__main__":
    render()
