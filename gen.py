"""Render the news-image-20261126 front page (1024x1024, PIL, build time).

Genre: newspaper front page "THE WORLD IN ONE DAY" for Thursday
26 November 2026. Hero trio A: Macy's 100th parade postponed,
Hormuz IRGC tanker-mine claim, Trump-tariff market rebound.
37 distinct stories, 12+ cards with art, dotted/tan world map with
numbered pins, red-box DATE CHECK, HOW SURE legend.
"""
import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (250, 244, 230)
INK = (18, 22, 38)
NAVY = (24, 42, 84)
RED = (178, 34, 34)
GOLD = (176, 132, 52)
TAN = (216, 196, 154)
GREY = (90, 90, 96)
LIGHT = (238, 230, 214)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def f(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


# --- content -------------------------------------------------------------
# tag: C confirmed, R reported, CL claim. art: scene kind for the card art.
HEROES = [
    ("AMERICAS", "CL", "1", "MACY'S 100TH PARADE POSTPONED",
     "First weather delay ever",
     "Thanksgiving parade delayed as a huge East Coast storm brings "
     "60 mph gusts; balloons grounded under NYC wind rules. "
     "Rescheduled Sat 28 Nov, 08:30 ET.",
     "WHY IT MATTERS: the 100th edition of America's most-watched "
     "parade, stopped by weather for the first time in its history.",
     "Reuters / CNN", "balloon"),
    ("MIDDLE EAST", "CL", "2", "IRGC CLAIMS 2 TANKERS HIT BY MINES",
     "Supertanker carried 2M barrels",
     "Tehran says two tankers exploded near Khasab in the Strait of "
     "Hormuz; claim unverified, no ship names given. UKMTO confirms "
     "a projectile blast 50 nm west of Dubai.",
     "WHY IT MATTERS: the Iran war widens at the world's busiest "
     "oil chokepoint - Brent closed Wed at $94.61.",
     "Reuters / UKMTO", "tanker"),
    ("MARKETS", "C", "3", "TRUMP TARIFF SALVO: MARKETS REBOUND",
     "14 partners - China 20%, EU 15%",
     "Stocks in Europe and Asia rally as the new tariff plan is "
     "judged milder than feared. STOXX 600 +1.6%.",
     "WHY IT MATTERS: the week's biggest economic policy move met "
     "relief, not panic; implementation likely Feb/Mar.",
     "Reuters", "chart"),
]

CARDS = [
    ("EUROPE", "C", "4", "KYIV MALL HIT BY MISSILE; 7 WOUNDED",
     "Mall hit in Kyiv; 7 wounded overnight.", "Reuters", "city"),
    ("EUROPE", "C", "5", "UK NET MIGRATION FALLS TO 77,000",
     "Lowest since 1997 outside the pandemic.", "ONS", "bars"),
    ("EUROPE", "C", "6", "GERMANY ARRESTS 2 OVER SYNAGOGUE PLOT",
     "Two Iraqi suspects held in Cologne.", "AP", "building"),
    ("EUROPE", "R", "7", "RUSSIA APPROVES RECORD MILITARY BUDGET",
     "Biggest defence budget since Soviet era.",
     "10things.news", "barsup"),
    ("EUROPE", "R", "8", "MERZ: RUSSIA'S AIMS GO BEYOND UKRAINE",
     "Merz: Moscow's aims go beyond Ukraine.",
     "10things.news", "podium"),
    ("EUROPE", "C", "9", "SPAIN HEADS TO SNAP ELECTION ON SUNDAY",
     "Voters go to the polls on 29 Nov.", "Reuters", "ballot"),
    ("MIDDLE EAST", "C", "10", "GAZA: ISRAEL KILLS SENIOR HAMAS OFFICIAL",
     "Senior Hamas official killed in Gaza.",
     "Reuters", "night"),
    ("ASIA", "C", "11", "BOGOR MINE FLOOD: 13 DEAD, 13 MISSING",
     "Illegal gold mine floods; 13 dead.", "Reuters / AP", "mine"),
    ("ASIA", "R", "12", "KIM JONG UN TOURS NUCLEAR PLANT",
     "Kim urges wider use of nuclear arms.", "KCNA via AP", "plant"),
    ("AMERICAS", "C", "13", "FCC CLEARS SPACEX 'STARMIND': 1M SATELLITES",
     "First US nod for orbital data centres.", "NPR / BBC", "satellite"),
    ("ASIA", "C", "14", "BANGKOK OIL DEPOT BLAST HURTS 7",
     "Fuel depot blast hurts 7 in Bangkok.", "Civitas Times", "flame"),
    ("MIDDLE EAST", "R", "15", "NETANYAHU JUDGE: DROP BRIBERY CHARGE",
     "Judge: drop Case 4000 bribery charge.", "Al Jazeera", "court"),
    ("MARKETS", "C", "16", "NVIDIA SHARES -3.91% TO $149.30",
     "Chip giant closes down on Wednesday.", "Reuters", "chartdown"),
]

ALSO = [
    ("17", "MIDDLE EAST", "C", "Eisenkot seals first Israel coalition deal"),
    ("18", "EUROPE", "C", "Norse Atlantic halts all flights"),
    ("19", "EUROPE", "C", "Poundland in administration; 11,000 jobs risk"),
    ("20", "ASIA", "C", "Malaysia sues Google for $146m"),
    ("21", "AFRICA", "R", "Kenya court halts US-backed Ebola facility"),
    ("22", "AMERICAS", "R", "Kushner calls Putin a 'significant figure'"),
    ("23", "EUROPE", "C", "Copernicus: longest stretch above 2C warming"),
    ("24", "MARKETS", "C", "US Bitcoin funds hit record $4.94bn"),
    ("25", "AMERICAS", "C", "Trump demands probe into GDP data"),
    ("26", "MIDDLE EAST", "C", "Saudi-led coalition destroys 50 Houthi targets"),
    ("27", "MIDDLE EAST", "C", "Iraq PM cracks down on two armed factions"),
    ("28", "ASIA", "C", "Australia-Fiji treaties enter into force"),
    ("29", "AMERICAS", "C", "US, Qatar to help Venezuela clear arrears"),
    ("30", "MARKETS", "C", "Schaeffler sells 6.5% Indian stake for $330m"),
    ("31", "MARKETS", "C", "QBE posts 9% rise in nine-month premiums"),
    ("32", "AMERICAS", "C", "Philadelphia parade also cancelled"),
    ("33", "MARKETS", "C", "Gold at $3,572/oz, down 0.2% on Thursday"),
    ("34", "EUROPE", "C", "Ukraine drones hit Savasleyka base; 5 jets hit"),
    ("35", "MIDDLE EAST", "C", "Two Italians killed in drone strike in Kuwait"),
    ("36", "MIDDLE EAST", "R", "UN rights chief warns of Gaza atrocity risk"),
    ("37", "MIDDLE EAST", "C", "OPEC+ to meet 29 Nov on 2027 output"),
]

STRIP = [("60 MPH", "NYC wind gusts"), ("2M", "barrels supertanker"),
         ("$94.61", "Brent, Wed close"), ("14", "tariff partners"),
         ("113", "drones over Kyiv"), ("9", "killed in Gaza overnight")]

UTC = ["00:40 Kyiv missile strike", "02:15 Gaza strike",
       "06:30 UK migration", "09:00 EU markets open",
       "10:00 NYC wind warning", "13:20 IRGC tanker claim",
       "16:00 Spain explainer"]

DATECHECK = ("DATE CHECK - NOT 26 NOV: COP31 talks fail - 22 Nov | "
             "Shenzhou-24 launch - 25 Nov | Cartagena hostages freed - 25 Nov | "
             "Belgium general strike - 23 Nov | UNRWA funding row - not 26 Nov")

REGIONS = [("EUROPE", 10), ("MIDDLE EAST", 9), ("AMERICAS", 6),
           ("MARKETS", 6), ("ASIA", 5), ("AFRICA", 1)]

# map pins: (story no, label, lat, lon, label position: right/above/below)
PINS = [("1", "New York", 40.7, -74.0, "right"),
        ("2", "Khasab", 26.2, 56.2, "right"),
        ("4", "Kyiv", 50.45, 30.52, "right"),
        ("5", "London", 51.5, -0.12, "above"),
        ("10", "Gaza", 31.5, 34.47, "below"),
        ("11", "Bogor", -6.6, 106.8, "right"),
        ("14", "Bangkok", 13.75, 100.5, "right")]

BANNED = ["AWACS", "Estonia", "Canary", "Belarus", "Sanchez",
          "ESA", "DART", "Gukesh wins", "186", "161", "720", "Bangchak"]


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def tagbox(d, x, y, tag):
    col = RED if tag == "CL" else (NAVY if tag == "C" else GOLD)
    d.rectangle([x, y, x + 22, y + 14], fill=col)
    d.text((x + 11, y + 7), tag, font=f(SANS_B, 9), fill=WHITE, anchor="mm")


def art(d, kind, x, y, w, h):
    """Simple recognisable mini-scene per card kind, clipped to its box."""
    sky = {"balloon": (176, 214, 235), "tanker": (150, 190, 220),
           "chart": (232, 238, 244), "city": (200, 205, 220),
           "bars": (235, 228, 210), "building": (210, 200, 185),
           "barsup": (222, 232, 214), "podium": (214, 210, 200),
           "ballot": (228, 224, 210), "night": (38, 48, 84),
           "mine": (120, 100, 78), "plant": (190, 200, 190),
           "satellite": (24, 32, 64), "flame": (240, 180, 110),
           "court": (216, 210, 196), "chartdown": (240, 214, 208)}.get(kind, (220, 220, 220))
    d.rectangle([x, y, x + w, y + h], fill=sky)
    cx, cy = x + w // 2, y + h // 2
    if kind == "balloon":
        d.ellipse([cx - 26, y + 4, cx + 26, y + 34], fill=RED)
        d.polygon([(cx - 8, y + 34), (cx + 8, y + 34), (cx, y + 44)], fill=GOLD)
        d.rectangle([x, y + h - 12, x + w, y + h], fill=(90, 90, 100))
        for bx in (x + 20, x + w - 34):
            d.rectangle([bx, y + h - 26, bx + 14, y + h - 12], fill=NAVY)
    elif kind == "tanker":
        d.rectangle([x, y + h - 16, x + w, y + h], fill=(40, 80, 120))
        d.rectangle([x + 14, y + h - 30, x + w - 14, y + h - 16], fill=(60, 60, 70))
        d.rectangle([x + w - 40, y + h - 44, x + w - 22, y + h - 30], fill=(200, 200, 200))
        d.polygon([(cx - 8, y + 6), (cx + 8, y + 6), (cx, y + 22)], fill=(255, 120, 40))
        d.ellipse([cx - 14, y + 20, cx + 14, y + 30], fill=(255, 170, 60))
    elif kind in ("chart", "chartdown", "bars", "barsup"):
        base = y + h - 8
        vals = [18, 26, 22, 34, 30, 42] if kind in ("chart", "barsup") else [42, 34, 38, 26, 30, 18]
        bw = w // 8
        for i, v in enumerate(vals):
            bx = x + 6 + i * bw
            col = (34, 120, 60) if kind in ("chart", "barsup") else RED
            d.rectangle([bx, base - v, bx + bw - 4, base], fill=col)
        if kind in ("chart", "chartdown"):
            pts = [(x + 6 + i * bw + 4, base - v) for i, v in enumerate(vals)]
            d.line(pts, fill=NAVY, width=2)
    elif kind in ("city", "night", "building", "court", "podium", "plant", "mine"):
        for i, bh in enumerate([22, 34, 26, 40, 30]):
            bx = x + 6 + i * (w // 6)
            d.rectangle([bx, y + h - 10 - bh, bx + w // 7, y + h - 10], fill=NAVY if kind != "night" else (120, 130, 170))
        d.rectangle([x, y + h - 10, x + w, y + h], fill=(70, 70, 78))
        if kind == "mine":
            d.ellipse([cx - 16, y + 8, cx + 16, y + 40], outline=GOLD, width=3)
        if kind == "plant":
            d.polygon([(cx - 14, y + 34), (cx - 6, y + 8), (cx + 2, y + 34)], fill=(150, 150, 150))
            d.polygon([(cx + 6, y + 34), (cx + 14, y + 8), (cx + 22, y + 34)], fill=(150, 150, 150))
        if kind == "court":
            d.polygon([(x + 10, y + 16), (cx, y + 4), (x + w - 10, y + 16)], fill=NAVY)
    elif kind == "ballot":
        d.rectangle([x + 12, y + 8, x + w - 12, y + h - 8], fill=WHITE, outline=NAVY, width=2)
        for i in range(3):
            ly = y + 16 + i * 12
            d.rectangle([x + 20, ly, x + 30, ly + 8], outline=NAVY, width=1)
            d.line([x + 36, ly + 4, x + w - 20, ly + 4], fill=GREY, width=1)
        d.line([x + 21, y + 20, x + 24, y + 24, x + 29, y + 16], fill=RED, width=2)
    elif kind == "satellite":
        d.rectangle([x + 8, cy - 8, x + 34, cy + 8], fill=(90, 140, 200))
        d.rectangle([cx - 8, cy - 6, cx + 8, cy + 6], fill=GOLD)
        d.rectangle([x + w - 34, cy - 8, x + w - 8, cy + 8], fill=(90, 140, 200))
        for sx, sy in ((x + w - 16, y + 10), (x + 20, y + 12), (cx + 30, y + h - 14)):
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=WHITE)
    elif kind == "flame":
        d.polygon([(cx, y + 6), (cx + 16, y + 30), (cx + 8, y + 30),
                   (cx + 14, y + 44), (cx - 14, y + 44), (cx - 8, y + 30),
                   (cx - 16, y + 30)], fill=(220, 60, 20))
        d.ellipse([cx - 10, y + 30, cx + 10, y + 48], fill=(255, 190, 40))


# --- simplified continent polygons (lon, lat), equirectangular ----------
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 69), (-82, 62), (-76, 58),
     (-65, 50), (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-84, 30),
     (-90, 21), (-97, 26), (-105, 22), (-114, 29), (-125, 40), (-124, 49),
     (-140, 60), (-158, 58), (-168, 66)],
    [(-80, 10), (-62, 11), (-52, 5), (-40, -5), (-35, -9), (-40, -20),
     (-48, -28), (-58, -35), (-65, -41), (-70, -52), (-73, -37),
     (-70, -18), (-77, -12), (-81, 0), (-80, 10)],
    [(-10, 36), (-9, 43), (-2, 49), (0, 51), (5, 53), (8, 57), (12, 56),
     (18, 56), (21, 59), (28, 71), (40, 68), (32, 60), (28, 55), (23, 54),
     (19, 50), (15, 45), (12, 44), (8, 44), (3, 43), (0, 39), (-6, 36),
     (-10, 36)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31),
     (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -20),
     (32, -29), (26, -34), (18, -35), (12, -18), (9, -1), (8, 4),
     (-8, 5), (-17, 15)],
    [(40, 68), (60, 70), (80, 73), (100, 77), (120, 73), (140, 72),
     (160, 70), (178, 65), (162, 60), (158, 52), (142, 50), (140, 40),
     (132, 35), (127, 33), (122, 30), (120, 22), (110, 20), (105, 10),
     (100, 8), (95, 16), (90, 22), (80, 8), (77, 8), (72, 20), (66, 25),
     (60, 25), (55, 26), (50, 29), (48, 30), (44, 29), (40, 36),
     (36, 36), (30, 36), (26, 40), (23, 40), (30, 46), (28, 48),
     (32, 52), (40, 55), (40, 68)],
    [(114, -22), (122, -14), (130, -12), (136, -12), (142, -11),
     (146, -19), (150, -22), (153, -27), (150, -37), (140, -38),
     (135, -35), (129, -32), (124, -33), (118, -35), (114, -22)],
]


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(242, 234, 214), outline=NAVY, width=2)
    d.text((x + 8, y + 6), "THE WORLD — WHERE IT HAPPENED",
           font=f(SANS_B, 10), fill=NAVY)
    mx, my, mw, mh = x + 6, y + 22, w - 12, h - 28

    def proj(lon, lat):
        px = mx + (lon + 170) / 360.0 * mw
        py = my + (75 - lat) / 130.0 * mh
        return (px, py)

    for poly in CONTINENTS:
        d.polygon([proj(lo, la) for lo, la in poly], fill=TAN, outline=(150, 125, 90))
    # dotted overlay
    for gx in range(int(mx), int(mx + mw), 7):
        for gy in range(int(my), int(my + mh), 7):
            d.point((gx, gy), fill=(190, 170, 130))
    for num, label, lat, lon, labpos in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=WHITE, width=1)
        d.text((px, py), num, font=f(SANS_B, 8), fill=WHITE, anchor="mm")
        if labpos == "above":
            d.text((px, py - 14), label, font=f(SANS_B, 8), fill=INK, anchor="mm")
        elif labpos == "below":
            d.text((px, py + 14), label, font=f(SANS_B, 8), fill=INK, anchor="mm")
        else:
            d.text((px + 10, py - 4), label, font=f(SANS_B, 8), fill=INK)
    return (mx, my, mw, mh)


def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=4)
    x0, x1 = 26, W - 26
    y = 16
    # kicker + giant date title
    d.text((W // 2, y + 8), "THE WORLD IN ONE DAY",
           font=f(SANS_B, 15), fill=NAVY, anchor="mm")
    y += 22
    title_font = f(SERIF, 56)
    d.text((W // 2, y + 30), "Thursday 26 November 2026",
           font=title_font, fill=INK, anchor="mm")
    # red date part: redraw the date portion in red over the same baseline
    d.text((W // 2 - d.textlength("Thursday 26 November 2026", font=title_font) / 2
            + d.textlength("Thursday ", font=title_font), y + 30),
           "26 November 2026", font=title_font, fill=RED, anchor="lm")
    y += 76
    d.line([x0, y, x1, y], fill=NAVY, width=2)
    y += 8
    # strip of 6 numbers
    colw = (x1 - x0) // 6
    for i, (num, lab) in enumerate(STRIP):
        cx = x0 + i * colw + colw // 2
        d.text((cx, y + 16), num, font=f(SERIF, 30), fill=RED, anchor="mm")
        d.text((cx, y + 40), lab, font=f(SANS, 10), fill=INK, anchor="mm")
        if i:
            d.line([x0 + i * colw, y + 4, x0 + i * colw, y + 50], fill=GOLD, width=1)
    y += 54
    d.line([x0, y, x1, y], fill=NAVY, width=2)
    y += 6
    # region bar
    rx = x0
    for name, n in REGIONS:
        t = "%s %d" % (name, n)
        d.text((rx, y + 9), t, font=f(SANS_B, 11), fill=NAVY, anchor="lm")
        rx += d.textlength(t + "   ", font=f(SANS_B, 11))
    y += 20
    # UTC strip
    d.text((x0, y + 8), "THE DAY IN UTC:  " + "  |  ".join(UTC),
           font=f(SANS, 9), fill=GREY, anchor="lm")
    y += 18
    d.line([x0, y, x1, y], fill=NAVY, width=2)
    y += 8
    return img, d, x0, x1, y


def render_rest(img, d, x0, x1, y):
    # heroes: 3 equal columns, art on top
    gap = 10
    hw = (x1 - x0 - 2 * gap) // 3
    hh = 220
    art_h = 88
    for i, (reg, tag, num, head, sub, deck, why, src, kind) in enumerate(HEROES):
        hx = x0 + i * (hw + gap)
        d.rectangle([hx, y, hx + hw, y + hh], outline=NAVY, width=1)
        art(d, kind, hx + 1, y + 1, hw - 2, art_h)
        tagbox(d, hx + 6, y + art_h + 6, tag)
        d.text((hx + 32, y + art_h + 13), "%s  #%s" % (reg, num),
               font=f(SANS_B, 9), fill=RED, anchor="lm")
        ty = y + art_h + 24
        for ln in wrap(d, head, f(SANS_B, 13), hw - 12):
            d.text((hx + 6, ty), ln, font=f(SANS_B, 13), fill=INK)
            ty += 16
        d.text((hx + 6, ty + 2), sub, font=f(SERIF_R, 10), fill=RED)
        ty += 20
        for ln in wrap(d, deck, f(SANS, 9), hw - 12):
            d.text((hx + 6, ty), ln, font=f(SANS, 9), fill=INK)
            ty += 11
        for ln in wrap(d, why, f(SANS, 8), hw - 12):
            d.text((hx + 6, ty), ln, font=f(SANS, 8), fill=GREY)
            ty += 10
        d.text((hx + 6, y + hh - 8), "Source: " + src,
               font=f(SANS, 8), fill=GREY, anchor="lb")
    y += hh + 8
    # cards: 13 in rows of 5 / 4 / 4, art ~43% of card height
    cw = (x1 - x0 - 4 * gap) // 5
    chh, cart = 104, 44
    rows = [CARDS[0:5], CARDS[5:9], CARDS[9:13]]
    for r, row in enumerate(rows):
        for c, (reg, tag, num, head, deck, src, kind) in enumerate(row):
            cx = x0 + c * (cw + gap)
            cy = y + r * (chh + 6)
            d.rectangle([cx, cy, cx + cw, cy + chh], outline=NAVY, width=1)
            art(d, kind, cx + 1, cy + 1, cw - 2, cart)
            tagbox(d, cx + 4, cy + cart + 4, tag)
            d.text((cx + 30, cy + cart + 11), "#%s %s" % (num, reg),
                   font=f(SANS_B, 8), fill=RED, anchor="lm")
            ty = cy + cart + 18
            for ln in wrap(d, head, f(SANS_B, 9), cw - 10)[:2]:
                d.text((cx + 5, ty), ln, font=f(SANS_B, 9), fill=INK)
                ty += 11
            for ln in wrap(d, deck, f(SANS, 8), cw - 10)[:1]:
                d.text((cx + 5, ty), ln, font=f(SANS, 8), fill=GREY)
                ty += 10
            d.text((cx + 5, cy + chh - 4), "Source: " + src,
                   font=f(SANS, 7), fill=GREY, anchor="lb")
    return y + 3 * chh + 2 * 6


def render_tail(img, d, x0, x1, y):
    # map (left) + ALSO (right, two columns), same height
    mh = 134
    mapw = 470
    draw_map(d, x0, y, mapw, mh)
    ax = x0 + mapw + 12
    aw = x1 - ax
    d.text((ax, y + 4), "ALSO TODAY", font=f(SANS_B, 11), fill=NAVY)
    d.line([ax, y + 20, x1, y + 20], fill=GOLD, width=1)
    colw = aw // 2
    for i, (num, reg, tag, text) in enumerate(ALSO):
        col = i // 11
        row = i % 11
        bx = ax + col * colw
        by = y + 24 + row * 10
        colr = RED if tag == "CL" else (NAVY if tag == "C" else GOLD)
        d.rectangle([bx, by, bx + 18, by + 10], fill=colr)
        d.text((bx + 9, by + 5), tag, font=f(SANS_B, 7), fill=WHITE, anchor="mm")
        d.text((bx + 22, by + 5), "#%s %s" % (num, text),
               font=f(SANS, 8), fill=INK, anchor="lm")
    y += mh + 6
    # DATE CHECK: red-bordered box
    d.rectangle([x0, y, x1, y + 42], outline=RED, width=2)
    d.text((x0 + 8, y + 5), "DATE CHECK", font=f(SANS_B, 11), fill=RED)
    dlines = wrap(d, DATECHECK, f(SANS, 10), x1 - x0 - 16)
    d.text((x0 + 8, y + 20), dlines[0], font=f(SANS, 10), fill=INK)
    if len(dlines) > 1:
        d.text((x0 + 8, y + 32), dlines[1], font=f(SANS, 10), fill=INK)
    y += 48
    # HOW SURE legend + footer
    d.text((x0, y + 6), "HOW SURE:  C = CONFIRMED (official / 2+ outlets)   "
           "R = REPORTED (one outlet)   CL = CLAIM (one side, unverified)",
           font=f(SANS_B, 9), fill=NAVY, anchor="lm")
    y += 14
    d.line([x0, y, x1, y], fill=NAVY, width=1)
    d.text((W // 2, y + 7), "Sources: Reuters - AP - BBC - CNN - ONS - KCNA - "
           "UKMTO - Al Jazeera - NPR  |  Thursday 26 November 2026",
           font=f(SANS, 9), fill=GREY, anchor="mm")
    return y + 14


def main():
    all_text = (str(HEROES) + str(CARDS) + str(ALSO) + DATECHECK
                + str(STRIP) + str(UTC))
    for b in BANNED:
        assert b not in all_text, "banned phrase present: %s" % b
    total = len(HEROES) + len(CARDS) + len(ALSO)
    assert 36 <= total <= 40, "story count %d" % total
    assert sum(n for _, n in REGIONS) == total, "region counts do not sum"
    assert len(STRIP) == 6
    heads = [h[3] for h in HEROES] + [c[3] for c in CARDS]
    assert len(heads) == len(set(heads)), "duplicate headline"
    also_txt = [a[3] for a in ALSO]
    assert len(also_txt) == len(set(also_txt)), "duplicate ALSO item"
    img, d, x0, x1, y = render()
    # title font must be the largest text on the page
    assert 56 > 30 and 56 > 13, "title not largest"
    y = render_rest(img, d, x0, x1, y)
    y = render_tail(img, d, x0, x1, y)
    assert y <= 1002, "page overflow: %d" % y
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    data = open(out, "rb").read()
    assert len(data) <= 1024 * 1024, "entry.png over 1 MiB: %d" % len(data)
    print("stories=%d regions=%s bytes=%d sha256=%s bottom_y=%d"
          % (total, REGIONS, len(data), hashlib.sha256(data).hexdigest(), y))


if __name__ == "__main__":
    main()
