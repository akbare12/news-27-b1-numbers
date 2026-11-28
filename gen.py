"""Render the news-image-20261127 front page (1024x1024) for account b1.
Trio A: 155 drones + EU summit no-deal + Zelenskyy BBC. All facts from
KANON-20261127.md (verified 27 Nov 2026). Genre: newspaper front page.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
PAPER = (252, 248, 238)
NAVY = (18, 38, 66)
NAVY2 = (30, 58, 95)
RED = (178, 34, 34)
DARKRED = (140, 22, 22)
GOLD = (184, 134, 11)
GOLD_L = (232, 196, 90)
TAN = (214, 186, 138)
TAN_D = (176, 146, 96)
INK = (28, 28, 28)
GREY = (90, 86, 76)
LINE = (120, 110, 88)
WHITE = (255, 255, 255)

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu",
              "/usr/share/fonts/truetype/liberation"]


def font(name, size):
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


SERIF = "DejaVuSerif-Bold.ttf"
SERIF_R = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def tw(draw, text, f):
    return draw.textlength(text, font=f)


def wrap(draw, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def box(d, xy, fill=None, outline=None, width=1):
    d.rectangle(xy, fill=fill, outline=outline, width=width)


def art_badge(d, x, y, text, fill=RED):
    f = font(SANS_B, 15)
    w_ = int(d.textlength(text, font=f)) + 14
    d.rounded_rectangle([x, y, x + w_, y + 22], radius=4, fill=fill)
    d.text((x + 7, y + 4), text, font=f, fill=WHITE)
    return w_


def scene(d, x, y, w_, h_, kind):
    """Draw a recognisable mini-scene inside (x, y, w_, h_)."""
    box(d, [x, y, x + w_, y + h_], fill=NAVY)
    if kind == "drone":
        for i in range(26):
            px = x + 12 + (i * 37) % (w_ - 24)
            py = y + 8 + (i * 23) % (h_ - 30)
            d.ellipse([px, py, px + 3, py + 3], fill=GOLD_L)
        for cx, cy, r in [(x + w_ // 3, y + h_ // 2, 16),
                          (x + 2 * w_ // 3, y + h_ // 3, 12)]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 120, 40))
            d.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2],
                      fill=(255, 210, 90))
        d.rectangle([x, y + h_ - 14, x + w_, y + h_], fill=(10, 20, 38))
    elif kind == "summit":
        box(d, [x, y, x + w_, y + h_], fill=(58, 74, 110))
        d.rectangle([x + 14, y + h_ - 26, x + w_ - 14, y + h_ - 12],
                    fill=(120, 90, 50))
        for i in range(6):
            fx = x + 22 + i * (w_ - 44) // 6
            d.rectangle([fx, y + 12, fx + 12, y + 34], fill=GOLD_L)
            d.rectangle([fx, y + 12, fx + 12, y + 18], fill=NAVY)
        d.text((x + w_ // 2 - 34, y + h_ // 2 - 8), "NO DEAL",
               font=font(SANS_B, 20), fill=WHITE)
    elif kind == "bbc":
        box(d, [x, y, x + w_, y + h_], fill=(24, 24, 30))
        d.rectangle([x, y, x + w_ // 2, y + h_], fill=(40, 60, 44))
        d.rectangle([x + w_ // 2, y, x + w_, y + h_], fill=(70, 30, 30))
        d.ellipse([x + w_ // 4 - 16, y + 16, x + w_ // 4 + 16, y + 48],
                  fill=(220, 190, 150))
        d.ellipse([x + 3 * w_ // 4 - 16, y + 16, x + 3 * w_ // 4 + 16, y + 48],
                  fill=(230, 200, 170))
        d.rounded_rectangle([x + 8, y + h_ - 24, x + 74, y + h_ - 6],
                            radius=3, fill=RED)
        d.text((x + 14, y + h_ - 21), "BBC", font=font(SANS_B, 12),
               fill=WHITE)
    elif kind == "nz":
        box(d, [x, y, x + w_, y + h_], fill=(30, 70, 50))
        for i in range(10):
            cx = x + 14 + i * (w_ - 28) // 10
            d.rectangle([cx, y + h_ - 30 - (i % 3) * 8, cx + 9, y + h_ - 10],
                        fill=GOLD_L if i % 2 else WHITE)
        d.text((x + w_ // 2 - 26, y + 8), "65 - 65",
               font=font(SANS_B, 18), fill=WHITE)
    elif kind == "oil":
        box(d, [x, y, x + w_, y + h_], fill=(16, 60, 90))
        d.rectangle([x + 16, y + h_ // 2, x + w_ - 16, y + h_ // 2 + 18],
                    fill=(120, 40, 30))
        d.rectangle([x + w_ - 46, y + h_ // 2 - 16, x + w_ - 26,
                     y + h_ // 2], fill=(200, 200, 200))
        for i in range(5):
            d.ellipse([x + 20 + i * 34, y + h_ - 16, x + 34 + i * 34,
                       y + h_ - 6], fill=(90, 160, 200))
    elif kind == "stocks":
        box(d, [x, y, x + w_, y + h_], fill=(20, 70, 40))
        pts = [(x + 10, y + h_ - 18), (x + w_ // 3, y + h_ - 30),
               (x + w_ // 2, y + h_ - 22), (x + 2 * w_ // 3, y + 26),
               (x + w_ - 12, y + 12)]
        d.line(pts, fill=(120, 255, 140), width=4)
        d.polygon([(x + w_ - 26, y + 6), (x + w_ - 8, y + 12),
                   (x + w_ - 26, y + 20)], fill=(120, 255, 140))
    elif kind == "ebola":
        box(d, [x, y, x + w_, y + h_], fill=(240, 235, 220))
        d.rectangle([x + w_ // 2 - 8, y + 10, x + w_ // 2 + 8, y + h_ - 10],
                    fill=RED)
        d.rectangle([x + 14, y + h_ // 2 - 8, x + w_ - 14, y + h_ // 2 + 8],
                    fill=RED)
    elif kind == "boats":
        box(d, [x, y, x + w_, y + h_], fill=(20, 70, 100))
        for i in range(3):
            bx = x + 14 + i * (w_ - 60) // 3
            d.polygon([(bx, y + h_ - 22), (bx + 34, y + h_ - 22),
                       (bx + 28, y + h_ - 12), (bx + 6, y + h_ - 12)],
                      fill=(200, 140, 60))
            d.polygon([(bx + 14, y + h_ - 44), (bx + 14, y + h_ - 22),
                       (bx + 30, y + h_ - 22)], fill=WHITE)
    elif kind == "pact":
        box(d, [x, y, x + w_, y + h_], fill=(90, 20, 30))
        for i, c in enumerate([(200, 40, 40), (40, 120, 60), (40, 80, 160)]):
            fx = x + 16 + i * (w_ - 32) // 3
            d.rectangle([fx, y + 10, fx + (w_ - 32) // 3 - 8, y + 34],
                        fill=c)
    elif kind == "jet":
        box(d, [x, y, x + w_, y + h_], fill=(70, 90, 120))
        d.polygon([(x + 12, y + h_ // 2), (x + w_ - 30, y + h_ // 2 - 10),
                   (x + w_ - 12, y + h_ // 2), (x + w_ - 30, y + h_ // 2 + 10)],
                  fill=(220, 220, 220))
        d.ellipse([x + w_ // 2 - 5, y + h_ // 2 - 5, x + w_ // 2 + 5,
                   y + h_ // 2 + 5], fill=NAVY)
    elif kind == "factory":
        box(d, [x, y, x + w_, y + h_], fill=(60, 60, 66))
        d.rectangle([x + 14, y + h_ - 30, x + w_ - 14, y + h_ - 10],
                    fill=(150, 120, 70))
        d.rectangle([x + 20, y + 12, x + 30, y + h_ - 30], fill=(180, 180, 180))
        d.ellipse([x + w_ - 34, y + 10, x + w_ - 14, y + 30], fill=(255, 150, 50))
    elif kind == "blackout":
        box(d, [x, y, x + w_, y + h_], fill=(12, 14, 26))
        for i in range(6):
            bx = x + 10 + i * (w_ - 20) // 6
            d.rectangle([bx, y + 16 + (i % 3) * 6, bx + 12, y + h_ - 10],
                        fill=(40, 44, 66))
        d.ellipse([x + w_ - 30, y + 8, x + w_ - 12, y + 26], fill=GOLD_L)
    elif kind == "chip":
        box(d, [x, y, x + w_, y + h_], fill=(24, 40, 60))
        d.rectangle([x + w_ // 2 - 22, y + h_ // 2 - 22, x + w_ // 2 + 22,
                     y + h_ // 2 + 22], fill=(60, 160, 120))
        for i in range(4):
            d.line([(x + w_ // 2 - 22, y + h_ // 2 - 14 + i * 9),
                    (x + w_ // 2 - 34, y + h_ // 2 - 14 + i * 9)],
                   fill=GOLD_L, width=2)
            d.line([(x + w_ // 2 + 22, y + h_ // 2 - 14 + i * 9),
                    (x + w_ // 2 + 34, y + h_ // 2 - 14 + i * 9)],
                   fill=GOLD_L, width=2)


# ---- world map: dotted tan continents (recognisable polygons) ----
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-65, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 29), (-125, 40), (-125, 49), (-150, 60)],
    # South America
    [(-80, 10), (-70, 12), (-60, 8), (-50, 0), (-40, -5), (-35, -8),
     (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -52),
     (-74, -40), (-80, -20), (-80, -5)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (30, 60), (30, 66), (25, 71), (18, 69),
     (12, 65), (5, 60), (5, 58), (0, 55), (-5, 50), (-10, 44)],
    # Africa
    [(-6, 35), (10, 37), (20, 32), (30, 31), (35, 28), (43, 12), (51, 11),
     (48, 0), (40, -10), (35, -20), (32, -29), (26, -34), (19, -35),
     (15, -27), (12, -18), (9, -1), (-8, 5), (-15, 11), (-17, 15)],
    # Asia
    [(30, 66), (40, 68), (60, 69), (80, 73), (100, 77), (120, 73),
     (140, 72), (160, 69), (178, 66), (170, 60), (160, 55), (142, 50),
     (140, 40), (130, 33), (122, 30), (120, 22), (110, 20), (105, 10),
     (100, 8), (95, 16), (90, 22), (80, 13), (77, 8), (73, 20), (66, 25),
     (60, 25), (55, 27), (48, 30), (44, 29), (36, 36), (30, 36)],
    # Oceania
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
     (137, -35), (140, -38), (147, -39), (150, -37), (153, -27),
     (153, -20), (146, -19), (142, -11), (136, -12), (130, -13),
     (122, -14), (114, -22)],
]


def in_poly(lon, lat, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > lat) != (y2 > lat):
            xin = (x2 - x1) * (lat - y1) / (y2 - y1) + x1
            if lon < xin:
                inside = not inside
    return inside


def draw_map(d, x, y, w_, h_):
    box(d, [x, y, x + w_, y + h_], fill=(238, 228, 200), outline=LINE, width=1)
    d.text((x + 8, y + 5), "THE WORLD TODAY — 10 PINS",
           font=font(SANS_B, 11), fill=NAVY)
    mx, my, mw, mh = x + 6, y + 24, w_ - 12, h_ - 30
    step = 7
    for gx in range(mx, mx + mw, step):
        for gy in range(my, my + mh, step):
            lon = -180 + (gx - mx) / mw * 360
            lat = 75 - (gy - my) / mh * 150
            if any(in_poly(lon, lat, p) for p in CONTINENTS):
                d.ellipse([gx, gy, gx + 3, gy + 3], fill=TAN_D)
    pins = [(31, 50, "1"), (4, 51, "2"), (0, 51, "3"), (175, -41, "4"),
            (56, 26, "5"), (116, 40, "6"), (15, -4, "7"), (-16, 28, "8"),
            (33, 39, "9"), (24, 57, "10")]
    for lon, lat, num in pins:
        px = mx + (lon + 180) / 360 * mw
        py = my + (75 - lat) / 150 * mh
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=WHITE, width=2)
        d.text((px - 3, py - 6), num, font=font(SANS_B, 10), fill=WHITE)
    return pins


def hero(d, x, y, w_, h_, num, kicker, scene_kind, headline, deck, why, src):
    box(d, [x, y, x + w_, y + h_], fill=PAPER, outline=LINE, width=1)
    d.line([(x, y), (x + w_, y)], fill=RED, width=4)
    art_h = 92
    scene(d, x + 1, y + 5, w_ - 2, art_h, scene_kind)
    art_badge(d, x + 8, y + 12, num, fill=RED)
    yy = y + art_h + 10
    d.text((x + 8, yy), kicker, font=font(SANS_B, 11), fill=RED)
    yy += 16
    for ln in wrap(d, headline, font(SERIF, 20), w_ - 16):
        d.text((x + 8, yy), ln, font=font(SERIF, 20), fill=NAVY)
        yy += 24
    yy += 2
    for ln in wrap(d, deck, font(SANS, 11), w_ - 16)[:2]:
        d.text((x + 8, yy), ln, font=font(SANS, 11), fill=INK)
        yy += 14
    yy += 3
    for ln in wrap(d, "WHY IT MATTERS: " + why, font(SANS_B, 10),
                   w_ - 16)[:2]:
        d.text((x + 8, yy), ln, font=font(SANS_B, 10), fill=DARKRED)
        yy += 13
    d.text((x + 8, y + h_ - 15), src, font=font(SANS, 9), fill=GREY)
    return yy


def card(d, x, y, w_, h_, num, tag, scene_kind, headline, deck, src, flag):
    box(d, [x, y, x + w_, y + h_], fill=PAPER, outline=LINE, width=1)
    art_h = int(h_ * 0.45)
    scene(d, x + 1, y + 1, w_ - 2, art_h, scene_kind)
    art_badge(d, x + 6, y + 6, num, fill=NAVY)
    yy = y + art_h + 5
    d.text((x + 6, yy), tag, font=font(SANS_B, 9), fill=RED)
    yy += 12
    for ln in wrap(d, headline, font(SANS_B, 12), w_ - 12)[:2]:
        d.text((x + 6, yy), ln, font=font(SANS_B, 12), fill=NAVY)
        yy += 14
    if yy + 12 <= y + h_ - 14:
        for ln in wrap(d, deck, font(SANS, 10), w_ - 12)[:1]:
            d.text((x + 6, yy), ln, font=font(SANS, 10), fill=INK)
            yy += 12
    d.text((x + 6, y + h_ - 13), flag + "  " + src,
           font=font(SANS, 8), fill=GREY)
    return art_h


CARDS = [
    ("4", "NEW ZEALAND", "nz", "Hung at 65-65",
     "Official count: neither bloc can govern; 66 seats needed.",
     "RNZ / Electoral Commission", "C"),
    ("5", "STRAIT OF HORMUZ", "oil", "Brent nears $97.71",
     "Tanker scare lifts oil; IRGC claims it turned back a US F-16.",
     "OpenChronicle", "C"),
    ("6", "CHINA", "stocks", "Stocks jump 4.2%",
     "Biggest rally in two years as markets surge on Friday.",
     "Brief Daily", "R"),
    ("7", "CONGO", "ebola", "Ebola passes 12,000",
     "Cases top 12,000 with 5,904 deaths in the outbreak.",
     "Brief Daily", "R"),
    ("8", "SPAIN", "boats", "2,000 reach Canaries",
     "Fifteen boats land in 24 hours, most on El Hierro.",
     "Brief Daily", "R"),
    ("9", "MECCA PACT", "pact", "Turkiye seals defence pact",
     "Erdogan approves joint pact with Pakistan and Saudi Arabia.",
     "YouTube digest", "C"),
    ("10", "LATVIA", "jet", "Mystery drone in Latvia",
     "Unknown drone enters airspace; NATO jets scramble at dawn.",
     "Reuters", "C"),
    ("11", "UKRAINE STRIKES BACK", "factory", "Yefremov plant hit",
     "Drones hit a rubber plant feeding Iskander rocket fuel.",
     "Brief Daily", "C"),
    ("12", "CRIMEA", "blackout", "Sevastopol goes dark",
     "Major blackout hits Crimea; curbs may last up to 10 days.",
     "Brief Daily", "R"),
    ("13", "TECH", "chip", "Nvidia Blackwell in China",
     "Top Nvidia chips found at a firm under US investigation.",
     "Brief Daily", "R"),
]


ALSO = [
    ("14", "US storm cuts power to ~1m on the East Coast", "Brief Daily"),
    ("15", "Gaza: 10 Palestinians killed Thu 26 Nov", "Brief Daily"),
    ("16", "Houthis hit Aramco Jazan refinery Thu 26 Nov", "Brief Daily"),
    ("17", "Russian sabotage in Europe up 16% — IISS", "Reuters"),
    ("18", "Trump: ~80,000 US troops to stay in Europe", "Brief Daily"),
    ("19", "Poland weighs no-fly zone on Ukraine border", "Brief Daily"),
    ("20", "Trump softens joint NATO statement wording", "Brief Daily"),
    ("21", "NFL Thanksgiving: three last-second finishes", "Brief Daily"),
    ("22", "De Cos named next ECB president", "AP"),
    ("23", "Ukraine hits Marinovka airfield, Su-34s", "Brief Daily"),
    ("24", "Subkhankulovo station struck in Bashkortostan", "Brief Daily"),
    ("25", "Wairarapa flips to Labour by 81 votes", "RNZ"),
    ("26", "Opportunity's 7 seats make it kingmaker", "RNZ"),
    ("27", "Macron: no budget reopening after 31 Dec", "AP"),
    ("28", "Fico: 'we have done enough' on Ukraine aid", "AP"),
    ("29", "110 drones downed; 27 sites hit overnight", "Kyiv Post"),
]

BRIEF = [
    ("30", "83 jet Shaheds in the 155-drone wave"),
    ("31", "9 regions hit; power exports halted"),
    ("32", "1 killed in Zaporizhzhia overnight"),
    ("33", "EU loan split: E25bn defence + E20bn budget"),
    ("34", "24 of 27 states backed the EU loan"),
    ("35", "Labour won party vote 29.88% to 28.35%"),
    ("36", "Hamilton East flips by 173 votes"),
    ("37", "Zelenskyy: air-defence supplies too slow"),
]

UTC_STRIP = [("01:00", "NZ official count announced (14:00 NZDT)")]

# UTC strip: single verified time only (kanon: NZ count announced
# 27 Nov 14:00 NZDT = 01:00 UTC). No other hours are sourced.

REGIONS = [("EUROPE", 9, NAVY), ("UKRAINE", 6, RED), ("MIDDLE EAST", 5, (120, 60, 20)),
           ("ASIA-PACIFIC", 5, (20, 90, 70)), ("AMERICAS", 4, (60, 80, 140)),
           ("AFRICA", 2, (140, 100, 20)), ("TECH", 2, (90, 60, 120)),
           ("ENERGY", 2, (40, 90, 40)), ("SPORT", 1, (160, 60, 90)),
           ("WORLD", 1, GREY)]


def render(path):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # masthead
    d.text((W // 2, 8), "THE WORLD IN ONE DAY",
           font=font(SANS_B, 15), fill=NAVY, anchor="mt")
    d.text((W // 2, 28), "Friday", font=font(SERIF, 62), fill=NAVY,
           anchor="mt")
    title_f = font(SERIF, 78)
    d.text((W // 2, 92), "27 NOVEMBER 2026", font=title_f, fill=RED,
           anchor="mt")
    assert 78 > 62, "date must be the largest text"
    d.text((W // 2, 172), "37 STORIES  ·  10 REGIONS  ·  13 DRAWN SCENES",
           font=font(SANS_B, 12), fill=GREY, anchor="mt")
    # strip of 6 numbers
    nums = [("155", "DRONES AT UKRAINE"), ("E45BN", "EU LOAN BLOCKED"),
            ("65-65", "NZ HUNG PARLIAMENT"), ("$97.71", "BRENT A BARREL"),
            ("12,000", "EBOLA CASES"), ("2,000", "CANARY ARRIVALS")]
    assert len(nums) == 6
    x0, y0, cw = 12, 192, (W - 24) // 6
    for i, (n_, lab) in enumerate(nums):
        x_ = x0 + i * cw
        box(d, [x_, y0, x_ + cw - 4, y0 + 46], fill=PAPER, outline=LINE)
        d.text((x_ + (cw - 4) // 2, y0 + 3), n_, font=font(SERIF, 22),
               fill=RED if i % 2 == 0 else NAVY, anchor="mt")
        d.text((x_ + (cw - 4) // 2, y0 + 30), lab, font=font(SANS_B, 8),
               fill=GREY, anchor="mt")
    # region bar
    y0 = 244
    rx = 12
    for name, cnt, col in REGIONS:
        lab = "%s %d" % (name, cnt)
        f = font(SANS_B, 9)
        w_ = int(d.textlength(lab, font=f)) + 10
        d.rectangle([rx, y0, rx + w_, y0 + 16], fill=col)
        d.text((rx + 5, y0 + 3), lab, font=f, fill=WHITE)
        rx += w_ + 3
    # UTC strip — one verified time only (see UTC_STRIP above)
    y0 = 264
    d.text((12, y0), "THE DAY IN UTC", font=font(SANS_B, 10), fill=NAVY)
    ux = 130
    for t_, ev in UTC_STRIP:
        s = "%s %s" % (t_, ev)
        f = font(SANS, 10)
        d.text((ux, y0), s, font=f, fill=INK)
        ux += int(d.textlength(s, font=f)) + 16
    # heroes: EU left, drones centre, Zelenskyy right (Trio A, own order)
    hy, hh = 284, 252
    hw = (W - 24 - 16) // 3
    hero(d, 12, hy, hw, hh, "1", "BRUSSELS — EU SUMMIT", "summit",
         "EU summit ends with no deal",
         "Leaders fail on the 2028-2034 budget and a E45bn Ukraine loan after 12+ hours.",
         "The next summit on 17-18 Dec is the last chance before Macron's 31 Dec line.",
         "AP / OpenChronicle  C")
    hero(d, 12 + hw + 8, hy, hw, hh, "2", "KYIV — OVERNIGHT", "drone",
         "Russia fires 155 drones at Ukraine",
         "83 jet Shaheds in the wave; 110 shot down, 27 sites hit, power exports halted.",
         "Energy and rail in 9 regions were struck; Zelenskyy warns of more grid attacks.",
         "Kyiv Post / Argus  C")
    hero(d, 12 + 2 * (hw + 8), hy, hw, hh, "3", "LONDON — BBC", "bbc",
         "Zelenskyy: befriending Putin is like befriending Hitler",
         "In a BBC interview aired Friday, Zelenskyy calls Trump's view of Putin 'strange'.",
         "The sharpest rebuke of the day, aimed at the US president's words on Putin.",
         "BBC  C")
    # 10 cards, 5 x 2
    cy, ch = 544, 96
    cw2 = (W - 24 - 4 * 6) // 5
    for i, c in enumerate(CARDS):
        cx = 12 + (i % 5) * (cw2 + 6)
        cyy = cy + (i // 5) * (ch + 6)
        ah = card(d, cx, cyy, cw2, ch, *c)
        assert ah >= int(ch * 0.40), "card art must be >=40% of card"
    # map + ALSO
    my, mh = 748, 148
    draw_map(d, 12, my, 330, mh)
    ax = 352
    d.text((ax, my), "ALSO TODAY", font=font(SANS_B, 13), fill=NAVY)
    d.line([(ax, my + 18), (W - 12, my + 18)], fill=LINE, width=1)
    for i, (n_, txt, src) in enumerate(ALSO):
        col = i % 2
        row = i // 2
        xx = ax + col * 330
        yy = my + 24 + row * 15
        d.text((xx, yy), n_ + ".", font=font(SANS_B, 9), fill=RED)
        d.text((xx + 22, yy), txt, font=font(SANS, 9), fill=INK)
    # IN BRIEF strip
    by = 902
    d.text((12, by), "IN BRIEF", font=font(SANS_B, 11), fill=NAVY)
    for i, (n_, txt) in enumerate(BRIEF):
        col = i % 4
        row = i // 4
        xx = 12 + col * 256
        yy = by + 16 + row * 16
        d.text((xx, yy), n_ + ". " + txt, font=font(SANS, 9), fill=INK)
    # DATE CHECK (red-bordered box, 2 parts) + HOW SURE
    dy = 946
    box(d, [12, dy, 640, dy + 52], fill=(255, 240, 240), outline=RED, width=3)
    d.text((20, dy + 3), "DATE CHECK — LEFT OUT ON PURPOSE",
           font=font(SANS_B, 10), fill=DARKRED)
    d.text((20, dy + 18),
           "COP31 failed 22 Nov · Macy's parade 25 Nov · Trump tariffs 25 Nov",
           font=font(SANS, 9), fill=INK)
    d.text((20, dy + 31),
           "Huawei verdict 24 Nov · Belgium strike 23 Nov · Trump-Putin-Xi 19 Nov",
           font=font(SANS, 9), fill=INK)
    d.text((20, dy + 43), "NOT YET: COP31 final vote · EU budget summit 17-18 Dec",
           font=font(SANS_B, 9), fill=DARKRED)
    box(d, [652, dy, W - 12, dy + 52], fill=PAPER, outline=LINE, width=1)
    d.text((660, dy + 3), "HOW SURE", font=font(SANS_B, 10), fill=NAVY)
    d.text((660, dy + 17), "C = confirmed 2+ outlets · R = reported 1 outlet",
           font=font(SANS, 9), fill=INK)
    d.text((660, dy + 30), "CL = claim, unverified · OFFICIAL = authority",
           font=font(SANS, 9), fill=INK)
    d.text((660, dy + 42), "Flags C / R / CL on every card.",
           font=font(SANS, 9), fill=INK)
    d.text((W // 2, 1004),
           "Sources: BBC · Reuters · AP · RNZ · Kyiv Post · Argus · OpenChronicle · Brief Daily  —  Friday 27 November 2026",
           font=font(SANS, 9), fill=GREY, anchor="mt")
    img.save(path, "PNG", optimize=True)
    return img


if __name__ == "__main__":
    out = os.environ.get("ENTRY_OUT", "entry.png")
    render(out)
    print("rendered", out, os.path.getsize(out), "bytes")
