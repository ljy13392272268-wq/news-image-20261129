# -*- coding: utf-8 -*-
"""Render the Sunday 29 November 2026 front page to entry.png.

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

# Simplified Europe landmass for the inset, in lon/lat. The mainland has a
# Mediterranean south coast so it fills as land (the coastline-only
# CONTINENTS[3] draws as a thin band at this scale); Britain is separate.
INSET_EUROPE = [
    [(-9, 37), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70),
     (30, 68), (30, 60), (28, 55), (30, 50), (28, 45), (23, 40), (19, 42),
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
    # Europe lon -11..32, lat 35..71 into the inset box (258, 754, 126, 110).
    x = 258 + (lon + 11.0) / 43.0 * 126
    y = 754 + (71.0 - lat) / 36.0 * 110
    return x, y


def draw_scene(draw, scene, x0, y0, w, h, stat):
    """Flat vector scene for a big card, with a red data banner at its foot."""
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=SCENE_BG)
    if scene == "ballot":
        draw.rectangle([x0, y0, x0 + w, y0 + 8], fill=BRIGHT)
        draw.rectangle([x0, y0 + 8, x0 + w, y0 + 18], fill=(247, 196, 0))
        draw.rectangle([x0, y0 + 18, x0 + w, y0 + 26], fill=BRIGHT)
        bx, by = x0 + w // 2 - 52, y0 + 38
        draw.rectangle([bx, by, bx + 104, by + 34], fill=INK)
        draw.rectangle([bx - 6, by - 8, bx + 110, by + 2], fill=INK)
        draw.rectangle([bx + 32, by - 4, bx + 72, by + 1], fill=CREAM)
        draw.rectangle([bx + 18, by - 30, bx + 58, by - 4], fill=PAPER,
                       outline=INK)
        draw.line([bx + 26, by - 18, bx + 34, by - 10, bx + 50, by - 26],
                  fill=BRIGHT, width=4)
    elif scene == "andes":
        draw.rectangle([x0, y0, x0 + w, y0 + 10], fill=(247, 196, 0))
        draw.rectangle([x0, y0 + 10, x0 + w, y0 + 17], fill=(0, 90, 160))
        draw.rectangle([x0, y0 + 17, x0 + w, y0 + 24], fill=BRIGHT)
        draw.ellipse([x0 + w - 50, y0 + 28, x0 + w - 22, y0 + 56],
                     fill=(247, 196, 0))
        for (mx, mh) in [(x0 + 60, 40), (x0 + 150, 56), (x0 + 240, 44)]:
            my = y0 + h
            draw.polygon([(mx - 52, my), (mx, my - mh), (mx + 52, my)],
                         fill=(46, 110, 70))
            draw.polygon([(mx - 12, my - mh + 14), (mx, my - mh),
                          (mx + 12, my - mh + 14)], fill=PAPER)
    elif scene == "racecar":
        draw.rectangle([x0, y0, x0 + w, y0 + h - 24], fill=(30, 42, 66))
        for i in range(8):
            c = PAPER if i % 2 == 0 else INK
            draw.rectangle([x0 + w - 66 + i * 8, y0 + 8, x0 + w - 58 + i * 8,
                            y0 + 18], fill=c)
        draw.line([x0 + 26, y0 + 10, x0 + 58, y0 + 32], fill=(247, 196, 0),
                  width=3)
        draw.ellipse([x0 + 18, y0 + 2, x0 + 34, y0 + 18], fill=(247, 196, 0))
        draw.rectangle([x0, y0 + h - 24, x0 + w, y0 + h], fill=(60, 60, 60))
        cx, cy = x0 + 60, y0 + h - 48
        draw.polygon([(cx, cy), (cx + 150, cy - 4), (cx + 190, cy + 8),
                      (cx + 150, cy + 14), (cx, cy + 14)], fill=BRIGHT)
        draw.polygon([(cx + 150, cy - 4), (cx + 168, cy - 16),
                      (cx + 196, cy - 16), (cx + 196, cy + 8),
                      (cx + 190, cy + 8)], fill=INK)
        draw.rectangle([cx + 96, cy - 12, cx + 128, cy + 2], fill=INK)
        for wx in (cx + 34, cx + 158):
            draw.ellipse([wx - 15, cy + 2, wx + 15, cy + 32], fill=INK)
            draw.ellipse([wx - 6, cy + 11, wx + 6, cy + 23],
                         fill=(160, 160, 160))
    # Red data banner across the foot of the scene.
    bh = 20
    draw.rectangle([x0, y0 + h - bh, x0 + w, y0 + h], fill=RED)
    sf = F_BOLD(12)
    d_text = stat
    draw.text((x0 + (w - sf.getlength(d_text)) / 2, y0 + h - bh + 4),
              d_text, font=sf, fill=(255, 255, 255))


def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    total = (len(stories.BIG) + len(stories.SMALL)
             + len(stories.TODAY_BRIEFS) + len(stories.CONTEXT_BRIEFS))
    region_counts = {}
    for card in stories.BIG + stories.SMALL:
        region_counts[card["region"]] = region_counts.get(card["region"], 0) + 1
    for brief in stories.TODAY_BRIEFS + stories.CONTEXT_BRIEFS:
        region_counts[brief["region"]] = region_counts.get(brief["region"], 0) + 1
    n_regions = len([c for c in region_counts if region_counts[c] > 0])

    # Masthead.
    d.text((24, 12), "THE WORLD IN ONE DAY", font=F_BOLD(13), fill=INK)
    right = "%d STORIES · %d REGIONS · SUN 29 NOV 2026" % (total, n_regions)
    d.text((1000 - F_BOLD(13).getlength(right), 12), right,
           font=F_BOLD(13), fill=INK)
    d.line([24, 32, 1000, 32], fill=INK, width=2)

    # Date title.
    d.text((24, 38), "Sunday 29 November 2026", font=F_SERIF(60), fill=INK)

    # Red sub-headline.
    d.text((24, 106), "SPAIN VOTES  ·  ECUADOR VOTES  ·  QATAR GP UNDER LIGHTS",
           font=F_BOLD(19), fill=RED)
    # Early-edition stamp at the right of the sub-headline row. The date
    # title is 902 px wide, so no stamp fits beside it; this row has room.
    d.rounded_rectangle([820, 100, 994, 130], radius=3, fill=PAPER,
                        outline=RED, width=2)
    stamp = "EARLY EDITION"
    stf = F_BOLD(18)
    d.text((820 + (174 - stf.getlength(stamp)) / 2, 106), stamp, font=stf,
           fill=RED)

    # Press line.
    press = ("PRESS TIME %s · THE DAY IS STILL RUNNING — "
             "FULL EDITION AFTER 29 NOV ENDS EVERYWHERE"
             % stories.PRESS_TIME)
    d.text((24, 132), press, font=F_BOLD(12), fill=GREY)

    # KPI strip.
    kx, ky, kw, kh, kgap = 24, 150, 159, 56, 4
    for i, (num, lab) in enumerate(stories.KPI):
        x = kx + i * (kw + kgap)
        d.rectangle([x, ky, x + kw, ky + kh], fill=PAPER, outline=INK)
        d.text((x + 8, ky + 4), num, font=F_BOLD(24), fill=RED)
        for j, line in enumerate(wrap(lab, F_REG(11), kw - 16)):
            d.text((x + 8, ky + 30 + j * 12), line, font=F_REG(11), fill=INK)

    # Region bar.
    rx, ry, rh = 24, 212, 20
    counts = region_counts
    x = rx
    for name, code, col in stories.REGIONS:
        n = counts.get(code, 0)
        if n == 0:
            continue
        seg = int(round(976 * n / total))
        d.rectangle([x, ry, x + seg - 2, ry + rh], fill=col)
        lab = "%s %d" % (name, n)
        lf = F_BOLD(12)
        if seg - 2 > lf.getlength(lab) + 12:
            d.text((x + 8, ry + 4), lab, font=lf, fill=(255, 255, 255))
        else:
            short = "%s %d" % (code, n)
            sf = F_BOLD(10)
            d.text((x + 8, ry + 5), short, font=sf, fill=(255, 255, 255))
        x += seg

    # UTC timeline.
    ty = 240
    d.text((24, ty), "UTC  \u2014  SUNDAY 29 NOVEMBER",
           font=F_BOLD(12), fill=INK)
    d.line([24, ty + 26, 1000, ty + 26], fill=INK, width=2)
    nodes = stories.TIMELINE
    for i, (t, lab) in enumerate(nodes):
        cx = 70 + i * (884 / (len(nodes) - 1))
        d.ellipse([cx - 5, ty + 21, cx + 5, ty + 31], fill=RED)
        tf = F_BOLD(12)
        d.text((cx - tf.getlength(t) / 2, ty + 34), t, font=tf, fill=RED)
        lf = F_REG(10)
        d.text((cx - lf.getlength(lab) / 2, ty + 50), lab, font=lf, fill=INK)

    # Big cards.
    by, bh, bw, bgap = 306, 196, 318, 11
    for i, card in enumerate(stories.BIG):
        x = 24 + i * (bw + bgap)
        d.rectangle([x, by, x + bw, by + bh], fill=PAPER, outline=INK)
        draw_scene(d, card["scene"], x + 1, by + 1, bw - 2, 72, card["stat"])
        d.text((x + 10, by + 80), card["kicker"], font=F_BOLD(11), fill=RED)
        label(d, x + bw - 92, by + 78, card["level"],
              LEVEL_COLOR[card["level"]], size=9)
        y = draw_wrapped(d, (x + 10, by + 98),
                         wrap(card["headline"], F_BOLD(21), bw - 20),
                         F_BOLD(21), INK, 24)
        draw_wrapped(d, (x + 10, y + 2),
                     wrap(card["text"], F_REG(12), bw - 20)[:3],
                     F_REG(12), INK, 15)
        d.text((x + 10, by + bh - 15), card["source"], font=F_REG(10),
               fill=GREY)

    # Small cards: 4 across, 2 rows.
    sy, sh, sw, sgap, srow = 512, 102, 238, 8, 10
    for i, card in enumerate(stories.SMALL):
        col, row = i % 4, i // 4
        x = 24 + col * (sw + sgap)
        y = sy + row * (sh + srow)
        d.rectangle([x, y, x + sw, y + sh], fill=PAPER, outline=INK)
        d.rectangle([x + 1, y + 1, x + sw - 1, y + 25],
                    fill=region_color(card["region"]))
        d.text((x + 8, y + 6), card["banner"], font=F_BOLD(13),
               fill=(255, 255, 255))
        label(d, x + sw - 74, y + 5, card["level"],
              LEVEL_COLOR[card["level"]], size=8)
        d.text((x + 8, y + 30), "%d \u00b7 %s" % (card["n"], card["region"]),
               font=F_BOLD(10), fill=RED)
        y2 = draw_wrapped(d, (x + 8, y + 44),
                          wrap(card["headline"], F_BOLD(14), sw - 16)[:1],
                          F_BOLD(14), INK, 16)
        draw_wrapped(d, (x + 8, y2 + 2),
                     wrap(card["text"], F_REG(11), sw - 16)[:2],
                     F_REG(11), INK, 13)
        d.text((x + 8, y + sh - 13), card["source"], font=F_REG(9), fill=GREY)

    # Bottom zone: map left, ALSO briefs right.
    d.text((24, 732), "THE WORLD  ·  WHERE THE STORIES SIT",
           font=F_BOLD(13), fill=INK)
    d.text((400, 732), "ALSO TODAY  ·  %d NEWS + %d CONTEXT"
           % (len(stories.TODAY_BRIEFS), len(stories.CONTEXT_BRIEFS)),
           font=F_BOLD(13), fill=INK)
    map_box = (24, 750, 226, 120)
    d.rectangle([24, 750, 384, 870], fill=PAPER, outline=INK)
    for poly in CONTINENTS:
        pts = [project(lon, lat, map_box) for lon, lat in poly]
        d.polygon(pts, fill=SAND, outline=INK)
    # Europe is too crowded for eight dots at this scale, so its dots live
    # in the inset at the right of the map; the box marks Europe on the
    # world map. No connector line: the inset moved 100 px right of the
    # box, so a line would run across Asia.
    d.rectangle([124, 756, 151, 788], outline=INK, width=1)
    placed = []
    for card in stories.BIG + stories.SMALL:
        if card["region"] == "EU":
            continue
        px, py = project(card["lon"], card["lat"], map_box)
        for ox, oy in [(0, 0), (17, 12), (-17, 12), (17, -12), (-17, -12)]:
            if all((px + ox - qx) ** 2 + (py + oy - qy) ** 2 > 20 ** 2
                   for qx, qy in placed):
                px, py = px + ox, py + oy
                break
        tx, ty = project(card["lon"], card["lat"], map_box)
        if (px, py) != (tx, ty):
            d.line([tx, ty, px, py], fill=INK, width=1)
        placed.append((px, py))
        d.ellipse([px - 9, py - 9, px + 9, py + 9],
                  fill=region_color(card["region"]), outline=PAPER)
        num = str(card["n"])
        nf = F_BOLD(10)
        d.text((px - nf.getlength(num) / 2, py - 7), num, font=nf,
               fill=(255, 255, 255))
    # Europe inset: the eight Europe dots at fixed readable positions.
    # The landmass is a simplified Europe (fat mainland with a
    # Mediterranean south coast, plus Britain) drawn from INSET_EUROPE:
    # CONTINENTS[3] is only a coastal band and reads as a stripe here.
    d.rectangle([258, 754, 384, 864], fill=PAPER, outline=INK)
    d.text((262, 758), "EUROPE", font=F_BOLD(10), fill=INK)
    for poly in INSET_EUROPE:
        pts = [inset_project(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=SAND, outline=INK)
    for card in stories.BIG + stories.SMALL:
        if card["region"] != "EU":
            continue
        px, py = stories.INSET_POS[card["n"]]
        ax, ay = stories.INSET_ANCHOR[card["n"]]
        if (px, py) != (ax, ay):
            d.line([ax, ay, px, py], fill=INK, width=1)
            d.ellipse([ax - 2, ay - 2, ax + 2, ay + 2], fill=INK)
    for card in stories.BIG + stories.SMALL:
        if card["region"] != "EU":
            continue
        px, py = stories.INSET_POS[card["n"]]
        d.ellipse([px - 6, py - 6, px + 6, py + 6],
                  fill=region_color(card["region"]), outline=PAPER)
        num = str(card["n"])
        nf = F_BOLD(9)
        d.text((px - nf.getlength(num) / 2, py - 6), num, font=nf,
               fill=(255, 255, 255))

    # Briefs, two columns of six, row-major. TODAY items come first (ink
    # text); CONTEXT items follow, marked CTX and drawn in grey. The
    # section title states the split, so the story count stays honest.
    all_briefs = ([(b, True) for b in stories.TODAY_BRIEFS]
                  + [(b, False) for b in stories.CONTEXT_BRIEFS])
    for i, (brief, today) in enumerate(all_briefs):
        col = i % 2
        row = i // 2
        x = 400 + col * 300
        y = 744 + row * 22
        d.ellipse([x, y + 3, x + 7, y + 10],
                  fill=region_color(brief["region"]))
        if today:
            d.text((x + 12, y), brief["text"], font=F_REG(10), fill=INK)
            d.text((x + 12, y + 11), brief["src"], font=F_REG(8), fill=GREY)
        else:
            d.text((x + 11, y), "CTX", font=F_BOLD(8), fill=GREY)
            d.text((x + 35, y), brief["text"], font=F_REG(10), fill=GREY)
            d.text((x + 35, y + 11), brief["src"], font=F_REG(8), fill=GREY)

    # DATE CHECK box.
    d.rectangle([24, 878, 1000, 960], outline=RED, width=2)
    d.text((34, 884), "DATE CHECK \u2014 NOT 29 NOVEMBER: THESE STORIES ARE "
                      "FROM OTHER DAYS",
           font=F_BOLD(12), fill=RED)
    for i, (when, text) in enumerate(stories.DATE_CHECK):
        col = i // 5
        row = i % 5
        x = 34 + col * 488
        yy = 900 + row * 11.5
        d.text((x, yy), when, font=F_BOLD(9.5), fill=RED)
        d.text((x + 52, yy), text, font=F_REG(9.5), fill=INK)

    # Footer.
    d.text((24, 966), "HOW SURE:  CONFIRMED = two or more outlets  \u00b7  "
                      "OFFICIAL = on the record  \u00b7  REPORTED = one wire "
                      "or outlet  \u00b7  CLAIM = one side's account",
           font=F_REG(10), fill=GREY)
    d.text((24, 982), "Sources: Reuters · AP · BBC · Al Jazeera "
                      "· Prensa Latina · CNE · OAS · FIDE "
                      "· Chess.com · El País · Interior Ministry "
                      "· Supreme Court · 40dB · People's Daily "
                      "· BloodHorse. Pictures drawn in code.",
           font=F_REG(10), fill=GREY)
    d.text((24, 998), "Map dots are numbered to match the cards; Europe dots "
                      "are in the inset. Africa / N. America: no verified "
                      "29 Nov story at press time.",
           font=F_REG(10), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    small = img.resize((300, 300), Image.LANCZOS)
    small.save(os.path.join(HERE, "entry_300.png"), optimize=True)
    print("wrote %s" % out)


if __name__ == "__main__":
    render()
