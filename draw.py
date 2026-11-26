"""Draw the news-image entry: a one-page newspaper front for one day's news.

All drawing is done with PIL only. Fonts are Google Sans static weights
bundled in fonts/. The render is deterministic: same input, same bytes.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 230)
INK = (26, 26, 26)
RED = (185, 28, 28)
RED_DARK = (140, 20, 20)
NAVY = (30, 58, 95)
TEAL = (14, 90, 86)
GOLD = (176, 132, 30)
GREY = (110, 104, 92)
LIGHT = (233, 226, 210)
OCEAN = (207, 224, 234)
LAND = (217, 201, 163)
LAND_EDGE = (138, 122, 90)

BASE = os.path.dirname(os.path.abspath(__file__))


def font(name, size):
    return ImageFont.truetype(os.path.join(BASE, "fonts", name), size)


F_REG = lambda s: font("GoogleSans-Regular.ttf", s)
F_MED = lambda s: font("GoogleSans-Medium.ttf", s)
F_SEMI = lambda s: font("GoogleSans-SemiBold.ttf", s)
F_BOLD = lambda s: font("GoogleSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, fnt_name, start, max_w, min_size=20):
    size = start
    while size > min_size:
        f = font(fnt_name, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return font(fnt_name, min_size)


def text(draw, xy, s, fnt, fill=INK, anchor="la"):
    draw.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def draw_burst(d, cx, cy, r, color):
    """Explosion starburst: filled circle + radiating spikes."""
    d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45], fill=color)
    for a in range(0, 360, 30):
        rad = math.radians(a)
        x1 = cx + math.cos(rad) * r * 0.4
        y1 = cy + math.sin(rad) * r * 0.4
        x2 = cx + math.cos(rad) * r
        y2 = cy + math.sin(rad) * r
        d.line([x1, y1, x2, y2], fill=color, width=3)


def lead_art(d, kind, x, y, w, h):
    """Simple illustrated scene for a lead card. (x, y, w, h) is the art box."""
    if kind == "gaza":
        d.rectangle([x, y, x + w, y + h], fill=(16, 24, 52))
        # stars
        for sx, sy in [(20, 12), (70, 22), (150, 10), (220, 18), (280, 8), (110, 30), (250, 32)]:
            d.ellipse([x + sx - 1, y + sy - 1, x + sx + 1, y + sy + 1], fill=(255, 255, 255))
        # skyline
        for bx, bw, bh in [(0, 46, 52), (48, 34, 70), (84, 52, 44), (138, 38, 62),
                           (178, 44, 48), (224, 36, 66), (262, 40, 54), (302, 18, 40)]:
            d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(8, 12, 28))
            for wy in range(y + h - bh + 8, y + h - 6, 12):
                d.rectangle([x + bx + 6, wy, x + bx + 12, wy + 5], fill=(255, 190, 60))
        draw_burst(d, x + 100, y + 34, 20, (255, 150, 40))
        draw_burst(d, x + 240, y + 26, 15, (255, 110, 30))
        draw_burst(d, x + 170, y + 48, 11, (255, 190, 80))
    elif kind == "korea":
        d.rectangle([x, y, x + w, y + h], fill=(122, 16, 16))
        # mountains
        d.polygon([(x, y + h), (x + 70, y + 34), (x + 140, y + h)], fill=(60, 8, 8))
        d.polygon([(x + 110, y + h), (x + 200, y + 22), (x + 290, y + h)], fill=(80, 10, 10))
        # rocket
        rx, ry = x + w // 2 - 14, y + 12
        d.polygon([(rx + 14, ry), (rx + 26, ry + 26), (rx + 2, ry + 26)], fill=(240, 240, 240))
        d.rectangle([rx + 2, ry + 26, rx + 26, ry + 62], fill=(220, 220, 220))
        d.rectangle([rx + 8, ry + 40, rx + 20, ry + 50], fill=(185, 28, 28))
        d.polygon([(rx + 2, ry + 62), (rx - 6, ry + 76), (rx + 2, ry + 68)], fill=(240, 200, 60))
        d.polygon([(rx + 26, ry + 62), (rx + 34, ry + 76), (rx + 26, ry + 68)], fill=(240, 200, 60))
        # flame
        d.polygon([(rx + 8, ry + 62), (rx + 20, ry + 62), (rx + 14, ry + 84)], fill=(255, 150, 40))
        # red star
        sx, sy = x + 34, y + 22
        d.ellipse([sx - 12, sy - 12, sx + 12, sy + 12], fill=(255, 220, 60))
        d.text((sx, sy), "*", font=F_BOLD(22), fill=(185, 28, 28), anchor="mm")
    elif kind == "ebola":
        d.rectangle([x, y, x + w, y + h], fill=(10, 70, 62))
        # virus circles with spikes
        for cx, cy, r in [(60, 42, 26), (170, 30, 20), (260, 52, 24), (120, 74, 16), (215, 82, 14)]:
            for a in range(0, 360, 45):
                rad = math.radians(a)
                x1 = cx + math.cos(rad) * r * 0.8
                y1 = cy + math.sin(rad) * r * 0.8
                x2 = cx + math.cos(rad) * (r + 7)
                y2 = cy + math.sin(rad) * (r + 7)
                d.line([x + x1, y + y1, x + x2, y + y2], fill=(255, 120, 90), width=3)
            d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=(200, 60, 50))
            d.ellipse([x + cx - r * 0.45, y + cy - r * 0.45, x + cx + r * 0.45, y + cy + r * 0.45],
                      fill=(140, 30, 30))
        # medical cross badge
        bx, by = x + w - 52, y + h - 52
        d.rectangle([bx, by, bx + 40, by + 40], fill=(255, 255, 255))
        d.rectangle([bx + 16, by + 6, bx + 24, by + 34], fill=(185, 28, 28))
        d.rectangle([bx + 6, by + 16, bx + 34, by + 24], fill=(185, 28, 28))


def mini_icon(d, kind, x, y, w, h):
    """Tiny pictogram for a medium card header strip."""
    cx, cy = x + w // 2, y + h // 2
    if kind == "chart":
        pts = [(x + 8, y + h - 8), (x + w * 0.3, y + 12), (x + w * 0.55, y + h - 14),
               (x + w * 0.8, y + 8), (x + w - 8, y + h - 6)]
        d.line(pts, fill=(255, 255, 255), width=3, joint="curve")
        for px, py in pts:
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 220, 60))
    elif kind == "flag":
        d.line([x + 10, y + 4, x + 10, y + h - 4], fill=(255, 255, 255), width=3)
        d.polygon([(x + 10, y + 5), (x + w - 10, y + 10), (x + 10, y + h // 2)], fill=(255, 220, 60))
    elif kind == "satellite":
        d.rectangle([cx - 8, cy - 5, cx + 8, cy + 5], fill=(255, 255, 255))
        d.rectangle([cx - 26, cy - 3, cx - 10, cy + 3], fill=(255, 220, 60))
        d.rectangle([cx + 10, cy - 3, cx + 26, cy + 3], fill=(255, 220, 60))
        d.line([cx + 12, cy - 12, cx + 26, cy - 26], fill=(255, 255, 255), width=2)
        d.ellipse([cx + 22, cy - 30, cx + 30, cy - 22], fill=(255, 255, 255))
    elif kind == "football":
        d.ellipse([cx - 12, cy - 9, cx + 12, cy + 9], fill=(139, 69, 19))
        d.line([cx - 12, cy, cx + 12, cy], fill=(255, 255, 255), width=2)
        for lx in (-6, 0, 6):
            d.line([cx + lx, cy - 5, cx + lx, cy + 5], fill=(255, 255, 255), width=2)
    elif kind == "basketball":
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(230, 110, 40))
        d.line([cx - 11, cy, cx + 11, cy], fill=(255, 255, 255), width=2)
        d.line([cx, cy - 11, cx, cy + 11], fill=(255, 255, 255), width=2)
        d.arc([cx - 11, cy - 11, cx + 11, cy + 11], 300, 60, fill=(255, 255, 255), width=2)
    elif kind == "bitcoin":
        d.text((cx, cy), "B", font=F_BOLD(22), fill=(255, 220, 60), anchor="mm")
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], outline=(255, 220, 60), width=2)
    elif kind == "mine":
        d.arc([cx - 12, cy - 4, cx + 12, cy + 14], 180, 360, fill=(255, 220, 60), width=4)
        d.line([cx - 12, cy + 8, cx + 12, cy + 8], fill=(255, 220, 60), width=4)
        d.ellipse([cx - 3, cy - 8, cx + 3, cy - 2], fill=(255, 255, 255))
    elif kind == "oil":
        d.polygon([(cx, cy - 13), (cx + 10, cy + 2), (cx + 7, cy + 11), (cx - 7, cy + 11),
                   (cx - 10, cy + 2)], fill=(40, 40, 40))
        d.ellipse([cx - 3, cy + 2, cx + 1, cy + 8], fill=(255, 255, 255))
    elif kind == "globe":
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], outline=(255, 255, 255), width=2)
        d.line([cx, cy - 12, cx, cy + 12], fill=(255, 255, 255), width=2)
        d.line([cx - 12, cy, cx + 12, cy], fill=(255, 255, 255), width=2)
    elif kind == "bank":
        d.polygon([(cx - 14, cy - 4), (cx + 14, cy - 4), (cx, cy - 14)], fill=(255, 220, 60))
        for lx in (-11, -4, 3, 10):
            d.line([cx + lx, cy - 2, cx + lx, cy + 10], fill=(255, 255, 255), width=3)
        d.line([cx - 14, cy + 12, cx + 14, cy + 12], fill=(255, 255, 255), width=3)


# --- world map ---------------------------------------------------------------
NA = [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 62), (-55, 47),
      (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
      (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-168, 66)]
SA = [(-80, 10), (-75, 5), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
      (-58, -35), (-65, -45), (-70, -54), (-73, -40), (-77, -20), (-80, -5), (-80, 10)]
EU = [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 58), (10, 59), (18, 56), (21, 55),
      (28, 59), (30, 70), (40, 68), (45, 60), (40, 50), (30, 46), (23, 40), (18, 40),
      (12, 44), (3, 42), (-2, 37), (-10, 36)]
AF = [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (43, 12),
      (51, 11), (48, 0), (40, -15), (35, -25), (28, -33), (18, -35), (12, -18), (9, 4),
      (-8, 5), (-17, 15)]
AS = [(40, 68), (60, 70), (80, 73), (110, 76), (140, 72), (170, 66), (178, 65),
      (162, 58), (158, 52), (142, 50), (140, 40), (135, 35), (127, 35), (122, 30),
      (120, 22), (110, 20), (105, 10), (100, 8), (97, 16), (92, 21), (88, 22),
      (80, 15), (77, 8), (72, 20), (66, 25), (60, 25), (56, 26), (50, 29), (48, 30),
      (44, 29), (40, 36), (36, 36), (30, 36), (40, 68)]
OC = [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35), (140, -38),
      (147, -39), (150, -37), (153, -27), (150, -22), (146, -19), (142, -11), (136, -12),
      (132, -12), (126, -14), (122, -17), (113, -22)]
GL = [(-45, 60), (-30, 68), (-20, 70), (-25, 76), (-40, 80), (-55, 76), (-58, 70),
      (-52, 64), (-45, 60)]
CONTINENTS = [NA, SA, EU, AF, AS, OC, GL]


def draw_map(d, x0, y0, w, h, pins):
    """pins: list of (number, lon, lat)."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=OCEAN, outline=GREY, width=1)

    def px(lon, lat):
        return (x0 + (lon + 170) / 360 * w, y0 + (75 - lat) / 130 * h)

    for poly in CONTINENTS:
        pts = [px(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    for num, lon, lat in pins:
        cx, cy = px(lon, lat)
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED, outline=(255, 255, 255), width=1)
        d.text((cx, cy - 1), str(num), font=F_BOLD(11), fill=(255, 255, 255), anchor="mm")


def render(date_line, subhead, stats, regions, leads, medium, briefs, datecheck, footer):
    """stats: [(big, label, source)]; regions: [(name, count, color)];
    leads: [{n, label, art, headline, deck, source, tag}];
    medium: [{n, label, icon, headline, deck, source, tag, color}];
    briefs: [{n, text, source}]."""
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 20  # margin
    CW = W - 2 * M  # 984

    # masthead
    d.text((M, 4), "THE WORLD IN ONE DAY", font=F_BOLD(20), fill=RED)
    right = "31 STORIES  ·  7 REGIONS  ·  EVERY ONE DATED 26 NOVEMBER 2026"
    d.text((W - M, 10), right, font=F_SEMI(13), fill=INK, anchor="ra")
    d.line([M, 30, W - M, 30], fill=INK, width=2)

    # giant date
    df = fit_font(d, date_line, "GoogleSans-Bold.ttf", 64, CW)
    d.text((M, 34), date_line, font=df, fill=INK)
    d.text((M, 104), subhead, font=F_MED(19), fill=RED)
    d.line([M, 130, W - M, 130], fill=INK, width=1)

    # stat strip: 6 boxes
    sy, sh = 138, 44
    bw = CW // 6
    for i, (big, label, src) in enumerate(stats):
        x = M + i * bw
        if i:
            d.line([x, sy + 4, x, sy + sh - 4], fill=GREY, width=1)
        bf = fit_font(d, big, "GoogleSans-Bold.ttf", 27, bw - 12)
        d.text((x + 6, sy), big, font=bf, fill=RED)
        lab_lines = wrap(d, label, F_REG(11), bw - 12)
        ly = sy + 26
        for ln in lab_lines[:2]:
            d.text((x + 6, ly), ln, font=F_REG(11), fill=INK)
            ly += 12
    d.line([M, 186, W - M, 186], fill=INK, width=1)

    # region strip: equal-width segments (proportional widths made the
    # smallest regions unreadable)
    ry, rh = 192, 22
    seg_w = CW / len(regions)
    x = M
    for name, count, color in regions:
        d.rectangle([x, ry, x + seg_w - 1, ry + rh], fill=color)
        lab = f"{name} {count}"
        d.text((x + seg_w / 2, ry + rh / 2 - 1), lab, font=F_BOLD(12),
               fill=(255, 255, 255), anchor="mm")
        x += seg_w

    # lead cards: 3 across (art 96 + label + headline 2 lines + deck 2 lines)
    ly0, lh = 222, 216
    cw = (CW - 24) // 3
    for i, card in enumerate(leads):
        x = M + i * (cw + 12)
        d.rectangle([x, ly0, x + cw, ly0 + lh], outline=INK, width=1, fill=(255, 255, 255))
        lead_art(d, card["art"], x + 1, ly0 + 1, cw - 2, 96)
        # red label banner over art bottom
        d.rectangle([x + 1, ly0 + 74, x + 1 + d.textlength(card["label"], font=F_BOLD(15)) + 16,
                     ly0 + 97], fill=RED)
        d.text((x + 9, ly0 + 76), card["label"], font=F_BOLD(15), fill=(255, 255, 255))
        # number + tag
        d.ellipse([x + 8, ly0 + 104, x + 26, ly0 + 122], fill=RED)
        d.text((x + 17, ly0 + 112), str(card["n"]), font=F_BOLD(12), fill=(255, 255, 255), anchor="mm")
        d.text((x + 32, ly0 + 106), card["tag"], font=F_BOLD(11), fill=RED)
        hl = wrap(d, card["headline"], F_BOLD(20), cw - 16)
        hy = ly0 + 124
        for ln in hl[:2]:
            d.text((x + 8, hy), ln, font=F_BOLD(20), fill=INK)
            hy += 22
        dl = wrap(d, card["deck"], F_REG(13), cw - 16)
        dy = hy + 2
        for ln in dl[:2]:
            d.text((x + 8, dy), ln, font=F_REG(13), fill=INK)
            dy += 15
        d.text((x + 8, ly0 + lh - 14), card["source"], font=F_MED(10), fill=GREY)

    # medium grid: 5 cols x 2 rows (headline <=2 lines, deck <=2 lines)
    gy0 = 448
    gw = (CW - 4 * 10) // 5
    gh = 106
    for i, card in enumerate(medium):
        r, c = divmod(i, 5)
        x = M + c * (gw + 10)
        y = gy0 + r * (gh + 8)
        d.rectangle([x, y, x + gw, y + gh], outline=INK, width=1, fill=(255, 255, 255))
        d.rectangle([x + 1, y + 1, x + gw - 1, y + 33], fill=card["color"])
        mini_icon(d, card["icon"], x + 1, y + 1, 44, 32)
        d.text((x + 48, y + 4), card["label"], font=F_BOLD(12), fill=(255, 255, 255))
        d.text((x + 48, y + 18), card["tag"], font=F_SEMI(10), fill=(255, 255, 255))
        hl = wrap(d, card["headline"], F_BOLD(14), gw - 12)
        hy = y + 36
        for ln in hl[:2]:
            d.text((x + 6, hy), ln, font=F_BOLD(14), fill=INK)
            hy += 15
        dl = wrap(d, card["deck"], F_REG(11), gw - 12)
        dy = hy + 1
        for ln in dl[:2]:
            d.text((x + 6, dy), ln, font=F_REG(11), fill=INK)
            dy += 12
        d.text((x + 6, y + gh - 11), card["source"], font=F_MED(9), fill=GREY)

    # bottom section headers
    by = 672
    d.text((M, by), "WHERE IT HAPPENED", font=F_BOLD(16), fill=INK)
    d.text((M + 300, by), "ALSO ON THURSDAY 26 NOVEMBER — 18 MORE STORIES",
           font=F_BOLD(15), fill=INK)
    d.line([M, by + 22, W - M, by + 22], fill=INK, width=1)

    # map (left) + brief list (right)
    my = by + 30
    pins = [(1, 34, 31), (2, 127, 40), (3, 23, -2), (4, 4, 51), (5, 0, 51),
            (6, 127, 37), (7, 139, 35), (8, -100, 30), (9, -118, 34), (10, -93, 45),
            (11, -30, 0), (12, 107, -7), (13, 56, 26)]
    draw_map(d, M, my, 284, 196, pins)
    d.text((M, my + 202), "Each number is the story with that number on this page.",
           font=F_REG(10), fill=GREY)

    # briefs: 2 columns x 9 rows
    bx0, bx1 = M + 300, M + 300 + 352
    col_w = 348
    for i, b in enumerate(briefs):
        col = 0 if i < 9 else 1
        row = i if i < 9 else i - 9
        x = bx0 if col == 0 else bx1
        y = my + row * 22
        d.text((x, y), f"{b['n']}", font=F_BOLD(12), fill=RED)
        txt = f"{b['text']} ({b['source']})"
        lines = wrap(d, txt, F_REG(12), col_w - 24)
        d.text((x + 22, y), lines[0], font=F_REG(12), fill=INK)
        if len(lines) > 1:
            d.text((x + 22, y + 12), lines[1], font=F_REG(12), fill=INK)

    # DATE CHECK box
    cy = 924
    d.rectangle([M, cy, W - M, cy + 56], outline=RED, width=2)
    d.text((M + 8, cy + 5), "DATE CHECK", font=F_BOLD(13), fill=RED)
    dc_lines = wrap(d, datecheck, F_REG(12), CW - 118)
    dy = cy + 5
    for ln in dc_lines[:3]:
        d.text((M + 110, dy), ln, font=F_REG(12), fill=INK)
        dy += 14

    # footer
    d.text((M, 990), footer, font=F_REG(11), fill=GREY)
    d.text((W - M, 990), "Original drawings", font=F_REG(11), fill=GREY, anchor="ra")

    return img
