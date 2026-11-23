#!/usr/bin/env python3
"""Draw THE WORLD front page for Sunday 22 November 2026 (entry v2).

Original work, written from scratch in this session: every headline, deck
and illustration is drawn here with Pillow flat vector shapes; no image,
text or code is copied from any other entry. Deterministic: no randomness,
no clock, no network. Run: python3 draw_front_page.py  -> entry.png

Layout follows the winning illustrated-newspaper structure: navy top bar,
serif date masthead, red subline, big-number strip, region chips, UTC
timeline, 3 illustrated leads, 6 illustrated medium stories, 6 illustrated
small stories, dotted world map with numbered pins, 21 more briefs,
DATE CHECK footer, sources + certainty legend, navy bottom bar.
36 stories in total, every one dated Sunday 22 November 2026 or labelled
FORECAST / CLAIM; older news is named in DATE CHECK, not on the page.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
CREAM = (246, 241, 227)
INK = (18, 18, 18)
RED = (176, 32, 32)
DARKRED = (140, 24, 24)
GREY = (96, 92, 84)
DARKGREY = (52, 50, 46)
RULE = (198, 192, 180)
NAVY = (16, 24, 48)
NAVY2 = (23, 36, 66)
SKY = (38, 68, 110)
TEAL = (15, 118, 110)
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

MX = 34                      # side margin
CW = 306                      # story column width
GUT = 18                      # gutter between story columns
COLX = [MX, MX + CW + GUT, MX + 2 * (CW + GUT)]   # 34, 358, 682


def F(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_MAST = F("DejaVuSerif-Bold.ttf", 52)
F_SUB = F("DejaVuSans-Bold.ttf", 14)
F_NUM = F("DejaVuSerif-Bold.ttf", 27)
F_NUMLAB = F("DejaVuSans.ttf", 9)
F_CHIP = F("DejaVuSans-Bold.ttf", 11)
F_TIME = F("DejaVuSans-Bold.ttf", 10)
F_TL = F("DejaVuSans.ttf", 10)
F_KICK = F("DejaVuSans-Bold.ttf", 11)
F_LEADH = F("DejaVuSerif-Bold.ttf", 19)
F_DECK = F("DejaVuSans.ttf", 10)
F_MKICK = F("DejaVuSans-Bold.ttf", 10)
F_MHEAD = F("DejaVuSerif-Bold.ttf", 14)
F_MDECK = F("DejaVuSans.ttf", 10)
F_STAG = F("DejaVuSans-Bold.ttf", 9)
F_SHEAD = F("DejaVuSerif-Bold.ttf", 13)
F_SDECK = F("DejaVuSans.ttf", 10)
F_SECT = F("DejaVuSans-Bold.ttf", 12)
F_BRIEF = F("DejaVuSans.ttf", 10)
F_BNUM = F("DejaVuSans-Bold.ttf", 10)
F_DATE = F("DejaVuSans-Bold.ttf", 11)
F_DATET = F("DejaVuSans.ttf", 11)
F_SRC = F("DejaVuSans.ttf", 9)
F_BAR = F("DejaVuSans-Bold.ttf", 11)
F_BAR2 = F("DejaVuSans.ttf", 10)


# ---------------------------------------------------------------- data
# Every story verified dated Sunday 22 November 2026 (happened or first
# reported that day), except items marked CLAIM (one side's account,
# labelled) and FORECAST (still to happen when drawn). Older items live
# in DATE_CHECK below, never as Sunday news.
SUBLINE = ("186 drones over Ukraine \u00b7 COP31 ends with no deal \u00b7 "
           "Iran's radar claim denied by Bahrain")

NUMBERS = [
    ("186", "drones launched at Ukraine in the night"),
    ("161", "brought down by air defences"),
    ("35%", "2035 power-share goal, kept in the draft"),
    ("$120bn", "adaptation fund target dropped"),
    ("720/9", "record Test total for India in NZ"),
    ("50", "points and 19 rebounds for Wembanyama"),
]

REGIONS = [
    ("EUROPE", 8, (15, 118, 110)),
    ("MIDDLE EAST", 4, (185, 28, 28)),
    ("AMERICAS", 7, (29, 78, 216)),
    ("ASIA-PACIFIC", 9, (194, 112, 10)),
    ("AFRICA", 3, (21, 128, 61)),
    ("OCEANIA", 3, (126, 34, 206)),
    ("WORLD", 2, (87, 83, 78)),
]

TIMELINE = [
    ("01:00", "Polls open in HK"),
    ("03:00", "Objections filed"),
    ("05:11", "Hamas wants talks"),
    ("05:30", "Verstappen seals it"),
    ("06:00", "COP31 vote is due"),
    ("07:30", "Approval slips"),
]

# tag shown on the illustration, place, topic, certainty, headline, deck
LEADS = [
    dict(n=1, tag="186 DRONES OVERNIGHT", place="KYIV REGION, UKRAINE",
         topic="WAR", cert="REPORTED",
         head="A night of 186 drones leaves Kyiv flats in ruins",
         deck="161 of 186 strike drones were downed \u2014 72 jet-powered. A "
              "five-storey block in Dymer came down; up to seven feared trapped, "
              "two hurt, nine got out. (Ukrainian Air Force)"),
    dict(n=2, tag="FINAL TEXT REFUSED", place="ANTALYA, T\u00dcRK\u0130YE",
         topic="CLIMATE", cert="REPORTED",
         head="COP31 ends with no deal as fossil-fuel text is refused",
         deck="The final text kept the 35%-by-2035 goal, dropped the $120bn "
              "target and admitted 1.5\u00b0C will be overshot. Europe and island "
              "states refused it; Kurum: no deal."),
    dict(n=3, tag="CLAIM VS DENIAL", place="MANAMA, BAHRAIN",
         topic="IRAN", cert="CLAIM",
         head="Iran says it hit two US radars; Bahrain says no",
         deck="Two Patriot radars destroyed Saturday night, the IRGC says. "
              "Bahrain: a civilian site was hit \u2014 a fire, no injuries. "
              "(Khaleej Times)"),
]

MEDIUM = [
    dict(n=4, tag="836 CANDIDATES", place="HONG KONG", topic="ELECTION",
         head="Hong Kong picks its Election Committee",
         deck="836 candidates chase 723 seats; 5,700 vote. (SCMP)"),
    dict(n=5, tag="720/9 DECLARED", place="WELLINGTON", topic="CRICKET",
         head="India post a record 720/9 in New Zealand",
         deck="Rahul 136, Pant 128, Gill 98; NZ 11/2. (ESPN)"),
    dict(n=6, tag="VERSTAPPEN WINS", place="LAS VEGAS", topic="FORMULA 1",
         head="Verstappen wins in Las Vegas",
         deck="Pole in 1:37.694; Norris 0.639 back. (FIA)"),
    dict(n=7, tag="50 POINTS", place="SAN ANTONIO", topic="NBA",
         head="Wembanyama's 50 powers Spurs past Pelicans",
         deck="50 points, 19 boards, 5 blocks; 114\u201391. (Reuters)"),
    dict(n=8, tag="SHIP ABLAZE", place="GULF OF FINLAND", topic="SEA",
         head="Fire still rages on cargo ship Sparta II",
         deck="Hit Saturday; Finland runs the rescue. (Reuters)"),
    dict(n=9, tag="POWER CUTS", place="TEHRAN, IRAN", topic="ENERGY",
         head="Iran starts rationing power as war damage bites",
         deck="Power off in turns, up to two hours daily. (Wires)"),
]

SMALL = [
    dict(n=10, tag="IN INTENSIVE CARE", place="BRAS\u00cdLIA, BRAZIL",
         topic="HEALTH",
         head="Bolsonaro in intensive care after bowel blockage",
         deck="Bowel blockage; stable, surgery possible. (Reuters)"),
    dict(n=11, tag="FBI PROBE", place="WASHINGTON", topic="CYBER",
         head="FBI investigates hack of its crime database",
         deck="Gun-dealer checks paused in Washington State. (AP)"),
    dict(n=12, tag="FLIGHTS GROUNDED", place="BRUSSELS", topic="TRAVEL",
         head="Belgian air controllers back Monday's strike",
         deck="Flights mostly grounded 07:00\u201321:00. (Wires)"),
    dict(n=13, tag="TOLL AT 19", place="MANIPUR, INDIA", topic="POISONING",
         head="Manipur toxic-liquor toll reaches 19",
         deck="600 in hospital, six arrested; toll was 16. (Xinhua)"),
    dict(n=14, tag="3 DEAD, 36 MISSING", place="CIKANDE, INDONESIA", topic="FIRE",
         head="Three dead, 36 missing in Cikande factory fire",
         deck="Fire ripped through the Banten plant. (DetikNews)"),
    dict(n=15, tag="1 DEAD, 16 HURT", place="JUN\u00cdN, PERU", topic="QUAKE TOLL",
         head="Peru quake toll now one dead, 16 hurt",
         deck="170 homes damaged in Jun\u00edn; toll now final. (Reuters)"),
]

# (number, region, one-line brief, source) — each a Sunday item
BRIEFS = [
    (16, "Europe", "Denmark throws out a Russian attach\u00e9", "Guardian"),
    (17, "Europe", "Zverev v Alcaraz, Turin ATP final, 17:00 GMT", "Forecast"),
    (18, "Asia-Pacific", "Japanese warmth to South Korea hits record 52%", "Yonhap"),
    (19, "Asia-Pacific", "Cambodia reports its first mpox case in 30 months", "Xinhua"),
    (20, "Asia-Pacific", "M5.9 quake strikes 898 km deep off Palawan", "EMSC"),
    (21, "Asia-Pacific", "Nepal's PM Shah reaches Delhi; Modi meeting on Monday", "IANS"),
    (22, "Asia-Pacific", "Taiwan holds a live-fire drill on Kinmen", "CNA"),
    (23, "Africa", "Kenya sends home its last Ebola patient", "Wires"),
    (24, "Africa", "Sudan's RSF blamed for killing civilians, among them 3 children", "Wires"),
    (25, "Africa", "Somalia expels the UAE ambassador and recalls its envoy", "Wires"),
    (26, "Oceania", "Cummins stays on as Australia's Test captain", "Wires"),
    (27, "Oceania", "Marles dismisses a US report on AUKUS submarines", "ABC"),
    (28, "Oceania", "Melbourne marks 70 years since the 1956 Olympics began", "ABC"),
    (29, "Americas", "Nvidia faces an SEC accounting inquiry, reports say", "Reports"),
    (30, "Middle East", "Hamas calls for urgent talks with mediators", "Al Jazeera"),
    (31, "Americas", "Trump wants a 'permanent' Iran deal; Doha is mediating", "Al Jazeera"),
    (32, "Middle East", "Eisenkot asks Likud to join coalition talks", "Straits Times"),
    (33, "World", "Gold stays near $3,553", "Reuters"),
    (34, "World", "Bitcoin back over $60,000 after Saturday's slide", "Market data"),
    (35, "Europe", "Estonia shuts five crossings on 1 Dec after sabotage bid", "Reuters"),
    (36, "Europe", "Liverpool v Man Utd, 16:30 GMT \u2014 Pochettino debut", "Forecast"),
]

DATE_CHECK = ("DATE CHECK \u2014 Kept off this page because they were first "
              "reported before Sunday: the 400-drone, 110-missile barrage "
              "(Thu 19\u2013Fri 20) \u00b7 the 148-drone night and Kryvyi Rih "
              "double-tap (Fri 20\u2013Sat 21) \u00b7 \u2018El Chapo Isidro\u2019 "
              "captured (Fri) \u00b7 Bayelsa boat, 24 dead (Fri) \u00b7 Gaza "
              "aid-van strike (Sat) \u00b7 BepiColombo\u2019s Mercury burn (Sat) "
              "\u00b7 Taiwan\u2019s short-selling ban, dated 23 Nov \u00b7 Voyager 1\u2019s "
              "one-light-day mark (before Thu). Tonight\u2019s true count: 186 "
              "drones, at the top of this page.")

SOURCES = ("Sources: Reuters, BBC, AP, Al Jazeera, The Guardian, Kyiv Post, "
           "SCMP, ESPNcricinfo, DetikNews and the wires named with each story. "
           "Pictures and map: original, drawn in code.")
CERTAINTY = ("CERTAINTY: REPORTED = carried by the day's wires \u00b7 CLAIM = "
             "one side's account, labelled as such \u00b7 FORECAST = still to "
             "happen when drawn")


# ---------------------------------------------------------------- helpers
def wrap(d, text, fnt, width, max_lines=None):
    """Greedy word wrap; optionally cap lines with an ellipsis."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and d.textlength(lines[-1] + "\u2026", font=fnt) > width:
            lines[-1] = lines[-1][:-1].rstrip()
        lines[-1] = lines[-1] + "\u2026"
    return lines


def text_c(d, cx, y, s, fnt, fill):
    d.text((cx, y), s, font=fnt, fill=fill, anchor="ma")


def tag_chip(d, x, y, s, fnt, bg=RED):
    """Small white-on-colour label; returns its width."""
    w = d.textlength(s, font=fnt) + 10
    h = 14
    d.rectangle([x, y, x + w, y + h], fill=bg)
    d.text((x + 5, y + 2), s, font=fnt, fill=(255, 255, 255))
    return w


def kicker_line(d, x, y, story, fnt):
    """'N PLACE · TOPIC' with the number in red; returns width used."""
    num = str(story["n"])
    rest = "  %s \u00b7 %s" % (story["place"], story["topic"])
    d.text((x, y), num, font=fnt, fill=RED)
    nw = d.textlength(num, font=fnt)
    d.text((x + nw, y), rest, font=fnt, fill=INK)
    return nw + d.textlength(rest, font=fnt)

# ---------------------------------------------------------------- illustrators
# Each draws a flat-vector scene into box (x, y, w, h). All shapes are
# coded here from scratch; no image is loaded or traced.
def illo_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(13, 20, 44))
    for sx, sy in [(0.12, 0.14), (0.3, 0.08), (0.5, 0.2), (0.68, 0.1),
                   (0.85, 0.18), (0.22, 0.3), (0.78, 0.3)]:
        d.ellipse([x + sx * w - 1, y + sy * h - 1, x + sx * w + 1, y + sy * h + 1],
                  fill=(220, 225, 240))
    bx, by = x + w * 0.62, y + h * 0.62
    d.polygon([(bx, by), (bx + w * 0.22, y + h), (bx - w * 0.05, y + h)],
              fill=(120, 150, 200))
    sky = [0.42, 0.55, 0.38, 0.6, 0.5]
    for i, sh in enumerate(sky):
        bx0 = x + i * w * 0.2
        d.rectangle([bx0, y + h * (1 - sh), bx0 + w * 0.17, y + h], fill=(24, 34, 64))
        for wy in range(3):
            d.rectangle([bx0 + 4, y + h * (1 - sh) + 8 + wy * 12,
                         bx0 + 8, y + h * (1 - sh) + 12 + wy * 12], fill=(255, 200, 90))
    for dx, dy in [(0.2, 0.28), (0.45, 0.18), (0.72, 0.32)]:
        cx, cy = x + dx * w, y + dy * h
        d.line([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 220, 120), width=2)
        d.line([cx - 6, cy + 6, cx + 6, cy - 6], fill=(255, 220, 120), width=2)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 120, 60))
    fx, fy = x + w * 0.86, y + h * 0.55
    d.polygon([(fx, fy - 10), (fx + 5, fy), (fx + 10, fy - 8), (fx + 14, fy + 2),
               (fx + 7, fy + 10), (fx, fy + 8)], fill=(255, 140, 40))


def illo_summit(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 214))
    d.ellipse([x + w * 0.06, y + h * 0.02, x + w * 0.34, y + h * 0.45],
              fill=(43, 140, 110))
    d.ellipse([x + w * 0.12, y + h * 0.08, x + w * 0.2, y + h * 0.28],
              fill=(120, 190, 130))
    d.rectangle([x, y + h * 0.62, x + w, y + h * 0.78], fill=(122, 82, 52))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(96, 62, 38))
    cols = [(176, 32, 32), (29, 78, 216), (194, 112, 10), (21, 128, 61),
            (126, 34, 206), (15, 118, 110)]
    for i, c in enumerate(cols):
        cx = x + w * (0.1 + i * 0.16)
        d.ellipse([cx - 7, y + h * 0.42, cx + 7, y + h * 0.58], fill=(232, 200, 170))
        d.pieslice([cx - 12, y + h * 0.56, cx + 12, y + h * 0.86], 180, 360, fill=c)
    for i, fc in enumerate([(176, 32, 32), (29, 78, 216), (21, 128, 61)]):
        fx = x + w * (0.42 + i * 0.14)
        d.line([fx, y + h * 0.18, fx, y + h * 0.42], fill=(60, 50, 40), width=2)
        d.rectangle([fx, y + h * 0.18, fx + 14, y + h * 0.3], fill=fc)


def illo_radar(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(13, 20, 44))
    for sx, sy in [(0.1, 0.12), (0.35, 0.08), (0.6, 0.16), (0.85, 0.1)]:
        d.ellipse([x + sx * w - 1, y + sy * h - 1, x + sx * w + 1, y + sy * h + 1],
                  fill=(220, 225, 240))
    for i, bx0 in enumerate([0.08, 0.42]):
        bx = x + w * bx0
        d.rectangle([bx, y + h * 0.55, bx + w * 0.2, y + h * 0.92], fill=(110, 116, 128))
        d.pieslice([bx - w * 0.03, y + h * 0.3, bx + w * 0.23, y + h * 0.62],
                   180, 360, fill=(200, 205, 215))
        d.line([bx + w * 0.1, y + h * 0.42, bx + w * 0.1, y + h * 0.55],
               fill=(200, 205, 215), width=3)
        fx = bx + w * 0.1
        d.polygon([(fx - 8, y + h * 0.55), (fx, y + h * 0.3), (fx + 8, y + h * 0.55)],
                  fill=(255, 140, 40))
    d.arc([x + w * 0.68, y + h * 0.15, x + w * 0.98, y + h * 0.75], 200, 20,
          fill=(255, 255, 255), width=3)
    ax, ay = x + w * 0.95, y + h * 0.28
    d.polygon([(ax, ay), (ax - 10, ay - 2), (ax - 4, ay + 8)], fill=(255, 255, 255))


def illo_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(15, 118, 110))
    d.rectangle([x + w * 0.3, y + h * 0.42, x + w * 0.72, y + h * 0.88],
                fill=(255, 255, 255))
    d.rectangle([x + w * 0.42, y + h * 0.42, x + w * 0.6, y + h * 0.48],
                fill=(15, 118, 110))
    d.polygon([(x + w * 0.38, y + h * 0.42), (x + w * 0.5, y + h * 0.14),
               (x + w * 0.62, y + h * 0.42)], fill=(255, 255, 255))
    d.line([x + w * 0.32, y + h * 0.72, x + w * 0.46, y + h * 0.86,
            x + w * 0.7, y + h * 0.58], fill=(176, 32, 32), width=4)


def illo_cricket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(34, 120, 60))
    d.rectangle([x + w * 0.1, y + h * 0.3, x + w * 0.9, y + h * 0.72],
                fill=(214, 186, 130))
    for i in range(3):
        sx = x + w * (0.2 + i * 0.04)
        d.line([sx, y + h * 0.36, sx, y + h * 0.56], fill=(255, 220, 90), width=2)
    d.polygon([(x + w * 0.34, y + h * 0.38), (x + w * 0.4, y + h * 0.4),
               (x + w * 0.36, y + h * 0.62), (x + w * 0.3, y + h * 0.6)],
              fill=(230, 210, 170))
    d.ellipse([x + w * 0.5 - 4, y + h * 0.45 - 4, x + w * 0.5 + 4, y + h * 0.45 + 4],
              fill=(176, 32, 32))
    d.rectangle([x + w * 0.7, y + h * 0.28, x + w * 0.88, y + h * 0.68],
                fill=(18, 28, 44))
    d.line([x + w * 0.73, y + h * 0.42, x + w * 0.85, y + h * 0.42],
           fill=(255, 255, 255), width=2)
    d.line([x + w * 0.73, y + h * 0.55, x + w * 0.85, y + h * 0.55],
           fill=(255, 255, 255), width=2)


def illo_f1(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 24, 30))
    for i in range(12):
        for j in range(2):
            if (i + j) % 2 == 0:
                d.rectangle([x + i * w / 12, y + j * h * 0.09,
                             x + (i + 1) * w / 12, y + (j + 1) * h * 0.09],
                            fill=(255, 255, 255))
    d.rectangle([x + w * 0.18, y + h * 0.5, x + w * 0.82, y + h * 0.66],
                fill=(200, 30, 30))
    d.polygon([(x + w * 0.38, y + h * 0.5), (x + w * 0.46, y + h * 0.32),
               (x + w * 0.62, y + h * 0.32), (x + w * 0.68, y + h * 0.5)],
              fill=(200, 30, 30))
    for wx in (0.3, 0.72):
        d.ellipse([x + w * wx - 9, y + h * 0.62, x + w * wx + 9, y + h * 0.8],
                  fill=(10, 10, 12))
    for i in range(3):
        d.line([x + w * 0.06, y + h * (0.72 + i * 0.07),
                x + w * 0.2, y + h * (0.72 + i * 0.07)], fill=(255, 255, 255), width=2)


def illo_nba(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(234, 110, 30))
    cx, cy, r = x + w * 0.38, y + h * 0.5, h * 0.3
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(160, 70, 10))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255), width=2)
    d.line([cx - r, cy, cx + r, cy], fill=(255, 255, 255), width=2)
    d.arc([cx - r, cy - r * 0.7, cx + r * 0.4, cy + r * 0.7], 270, 90,
          fill=(255, 255, 255), width=2)
    d.rectangle([x + w * 0.72, y + h * 0.22, x + w * 0.78, y + h * 0.62],
                fill=(255, 255, 255))
    d.ellipse([x + w * 0.68, y + h * 0.58, x + w * 0.8, y + h * 0.68],
              outline=(200, 60, 20), width=2)


def illo_ship(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 40, 80))
    d.polygon([(x + w * 0.08, y + h * 0.55), (x + w * 0.92, y + h * 0.55),
               (x + w * 0.82, y + h * 0.82), (x + w * 0.18, y + h * 0.82)],
              fill=(90, 96, 108))
    for i, c in enumerate([(176, 32, 32), (194, 112, 10), (29, 78, 216)]):
        d.rectangle([x + w * (0.16 + i * 0.2), y + h * 0.34,
                     x + w * (0.32 + i * 0.2), y + h * 0.55], fill=c)
    for fx in (0.22, 0.5, 0.76):
        px = x + w * fx
        d.polygon([(px - 8, y + h * 0.4), (px, y + h * 0.16), (px + 8, y + h * 0.4)],
                  fill=(255, 140, 40))
    d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(30, 70, 130))
    for i in range(4):
        d.line([x + w * (0.1 + i * 0.22), y + h * 0.9, x + w * (0.24 + i * 0.22),
                y + h * 0.9], fill=(200, 220, 250), width=2)


def illo_power(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 22, 34))
    for i, bh in enumerate([0.5, 0.68, 0.42]):
        bx0 = x + w * (0.08 + i * 0.3)
        d.rectangle([bx0, y + h * (1 - bh), bx0 + w * 0.24, y + h], fill=(44, 48, 66))
        d.rectangle([bx0 + 5, y + h * (1 - bh) + 8, bx0 + 9, y + h * (1 - bh) + 12],
                    fill=(255, 200, 90))
    d.polygon([(x + w * 0.62, y + h * 0.1), (x + w * 0.44, y + h * 0.52),
               (x + w * 0.56, y + h * 0.52), (x + w * 0.42, y + h * 0.92),
               (x + w * 0.68, y + h * 0.44), (x + w * 0.56, y + h * 0.44)],
              fill=(255, 210, 40))


def illo_hospital(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 240, 235))
    cx, cy = x + w * 0.5, y + h * 0.45
    d.rectangle([cx - 10, cy - 3.5, cx + 10, cy + 3.5], fill=(176, 32, 32))
    d.rectangle([cx - 3.5, cy - 10, cx + 3.5, cy + 10], fill=(176, 32, 32))
    pts = [(0.06, 0.85), (0.3, 0.85), (0.38, 0.8), (0.46, 0.9),
           (0.54, 0.82), (0.62, 0.85), (0.94, 0.85)]
    d.line([(x + px * w, y + py * h) for px, py in pts], fill=(21, 128, 61), width=2)


def illo_cyber(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 28, 52))
    cx, cy, r = x + w * 0.38, y + h * 0.42, h * 0.26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(120, 200, 255), width=3)
    d.line([cx + r * 0.7, cy + r * 0.7, cx + r * 1.3, cy + r * 1.3],
           fill=(120, 200, 255), width=3)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 210, 40))
    kx = x + w * 0.72
    d.ellipse([kx - 7, y + h * 0.3, kx + 7, y + h * 0.48], outline=(255, 210, 40), width=3)
    d.line([kx, y + h * 0.48, kx, y + h * 0.82], fill=(255, 210, 40), width=3)
    d.line([kx, y + h * 0.66, kx + 8, y + h * 0.66], fill=(255, 210, 40), width=3)


def illo_flights(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(125, 180, 225))
    cx, cy = x + w * 0.42, y + h * 0.48
    d.polygon([(cx - w * 0.32, cy), (cx + w * 0.3, cy - 6), (cx + w * 0.36, cy),
               (cx + w * 0.3, cy + 6)], fill=(255, 255, 255))
    d.polygon([(cx - w * 0.05, cy - 4), (cx + w * 0.08, cy - h * 0.3),
               (cx + w * 0.14, cy - 4)], fill=(255, 255, 255))
    d.polygon([(cx - w * 0.28, cy), (cx - w * 0.2, cy - h * 0.18),
               (cx - w * 0.14, cy)], fill=(255, 255, 255))
    d.line([x, y + h * 0.88, x + w, y + h * 0.88], fill=(60, 60, 60), width=2)
    rx, ry, rr = x + w * 0.82, y + h * 0.34, 9
    d.ellipse([rx - rr, ry - rr, rx + rr, ry + rr], outline=(176, 32, 32), width=3)
    d.line([rx - rr * 0.7, ry + rr * 0.7, rx + rr * 0.7, ry - rr * 0.7],
           fill=(176, 32, 32), width=3)


def illo_poison(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(194, 130, 20))
    bx = x + w * 0.3
    d.rectangle([bx, y + h * 0.34, bx + w * 0.22, y + h * 0.86], fill=(40, 30, 20))
    d.rectangle([bx + w * 0.07, y + h * 0.18, bx + w * 0.15, y + h * 0.34],
                fill=(40, 30, 20))
    d.rectangle([bx + w * 0.04, y + h * 0.5, bx + w * 0.18, y + h * 0.72],
                fill=(240, 230, 210))
    tx, ty = x + w * 0.66, y + h * 0.42
    d.polygon([(tx, ty - 11), (tx + 11, ty + 10), (tx - 11, ty + 10)],
              fill=(255, 220, 40))
    d.text((tx, ty - 4), "!", font=F("DejaVuSans-Bold.ttf", 13),
           fill=(20, 20, 20), anchor="ma")
    d.text((x + w * 0.88, y + h * 0.55), "19", font=F("DejaVuSans-Bold.ttf", 13),
           fill=(255, 255, 255), anchor="ma")


def illo_fire(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 124, 130))
    d.rectangle([x + w * 0.08, y + h * 0.5, x + w * 0.92, y + h * 0.9],
                fill=(70, 72, 78))
    for i in range(4):
        x0 = x + w * (0.08 + i * 0.21)
        d.polygon([(x0, y + h * 0.5), (x0 + w * 0.105, y + h * 0.34),
                   (x0 + w * 0.21, y + h * 0.5)], fill=(70, 72, 78))
    d.rectangle([x + w * 0.78, y + h * 0.22, x + w * 0.86, y + h * 0.5],
                fill=(90, 92, 98))
    for fx in (0.25, 0.5, 0.75):
        px = x + w * fx
        d.polygon([(px - 9, y + h * 0.5), (px, y + h * 0.2), (px + 9, y + h * 0.5)],
                  fill=(255, 140, 40))
        d.polygon([(px - 5, y + h * 0.5), (px, y + h * 0.32), (px + 5, y + h * 0.5)],
                  fill=(255, 210, 60))


def illo_quake(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 110, 70))
    hx, hy = x + w * 0.3, y + h * 0.42
    d.rectangle([hx, hy, hx + w * 0.34, hy + h * 0.34], fill=(250, 244, 230))
    d.polygon([(hx - 4, hy), (hx + w * 0.17, hy - h * 0.22),
               (hx + w * 0.34 + 4, hy)], fill=(176, 32, 32))
    d.rectangle([hx + w * 0.13, hy + h * 0.16, hx + w * 0.21, hy + h * 0.34],
                fill=(90, 60, 30))
    d.line([(x + w * 0.05, y + h * 0.82), (x + w * 0.3, y + h * 0.7),
            (x + w * 0.45, y + h * 0.86), (x + w * 0.7, y + h * 0.72),
            (x + w * 0.95, y + h * 0.84)], fill=(40, 26, 14), width=3)
    d.line([(x + w * 0.68, y + h * 0.18), (x + w * 0.74, y + h * 0.3),
            (x + w * 0.8, y + h * 0.14), (x + w * 0.88, y + h * 0.28)],
           fill=(255, 255, 255), width=2)


ILLOS = {1: illo_drones, 2: illo_summit, 3: illo_radar, 4: illo_ballot,
         5: illo_cricket, 6: illo_f1, 7: illo_nba, 8: illo_ship,
         9: illo_power, 10: illo_hospital, 11: illo_cyber, 12: illo_flights,
         13: illo_poison, 14: illo_fire, 15: illo_quake}


# ---------------------------------------------------------------- map
# Stylised dotted world map on a navy panel; continents are coarse
# ellipses of my own geometry, dots on a fixed 7px grid (deterministic).
CONTINENTS = [
    (0.02, 0.12, 0.30, 0.52),   # North America
    (0.20, 0.55, 0.35, 0.90),   # South America
    (0.47, 0.08, 0.63, 0.34),   # Europe
    (0.49, 0.40, 0.65, 0.74),   # Africa
    (0.62, 0.10, 0.97, 0.54),   # Asia
    (0.79, 0.55, 0.93, 0.68),   # SE Asia / Indonesia
    (0.85, 0.70, 0.98, 0.90),   # Oceania
]
PINS = {1: (0.61, 0.27), 2: (0.59, 0.35), 3: (0.65, 0.47), 4: (0.88, 0.44),
        5: (0.94, 0.84), 6: (0.10, 0.32), 7: (0.16, 0.44), 8: (0.60, 0.14),
        9: (0.70, 0.38), 10: (0.30, 0.66), 11: (0.18, 0.28), 12: (0.52, 0.22),
        13: (0.79, 0.46), 14: (0.85, 0.60), 15: (0.24, 0.60)}


def _in_ellipse(px, py, box):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    return ((px - cx) / rx) ** 2 + ((py - cy) / ry) ** 2 <= 1.0


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    step = 7
    gy = y + 4
    while gy < y + h - 2:
        gx = x + 4
        while gx < x + w - 2:
            fx, fy = (gx - x) / w, (gy - y) / h
            if any(_in_ellipse(fx, fy, c) for c in CONTINENTS):
                d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=(126, 152, 196))
            gx += step
        gy += step
    for n, (fx, fy) in sorted(PINS.items()):
        px, py = x + fx * w, y + fy * h
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((px, py - 6), str(n), font=F("DejaVuSans-Bold.ttf", 9),
               fill=(255, 255, 255), anchor="ma")

# ---------------------------------------------------------------- layout
def section_rule(d, y):
    d.line([(MX, y), (W - MX, y)], fill=INK, width=1)
    return y + 2


def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    y = 0

    # ---- top navy bar ----
    d.rectangle([0, 0, W, 24], fill=NAVY)
    d.text((MX, 6), "THE WORLD IN ONE DAY", font=F_BAR, fill=(255, 255, 255))
    rt = "36 STORIES \u00b7 7 REGIONS \u00b7 EVERY ONE DATED SUNDAY 22 NOVEMBER 2026"
    d.text((W - MX, 7), rt, font=F_BAR2, fill=(210, 216, 235), anchor="ra")
    y = 24

    # ---- masthead ----
    text_c(d, W // 2, y + 2, "Sunday 22 November 2026", F_MAST, INK)
    y = 90
    # ---- red subline ----
    text_c(d, W // 2, y + 2, SUBLINE, F_SUB, RED)
    y = 106
    y = section_rule(d, y)

    # ---- big-number strip ----
    ny = y + 4
    colw = (W - 2 * MX) / 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = MX + colw * (i + 0.5)
        text_c(d, cx, ny, num, F_NUM, RED)
        for li, line in enumerate(wrap(d, lab, F_NUMLAB, colw - 12, max_lines=2)):
            text_c(d, cx, ny + 30 + li * 10, line, F_NUMLAB, DARKGREY)
        if i < 5:
            dx = MX + colw * (i + 1)
            d.line([(dx, ny + 4), (dx, ny + 46)], fill=RULE, width=1)
    y = ny + 50

    # ---- region chips ----
    chips = []
    for name, count, color in REGIONS:
        s = "%s %d" % (name, count)
        chips.append((s, d.textlength(s, font=F_CHIP) + 22, color))
    total = sum(w for _, w, _ in chips) + 8 * (len(chips) - 1)
    cx = (W - total) / 2
    for s, w, color in chips:
        d.rectangle([cx, y, cx + w, y + 18], fill=color)
        text_c(d, cx + w / 2, y + 3, s, F_CHIP, (255, 255, 255))
        cx += w + 8
    y += 18

    # ---- UTC timeline ----
    d.rectangle([MX, y, MX + 108, y + 16], fill=NAVY)
    text_c(d, MX + 54, y + 2, "THE DAY IN UTC", F_TIME, (255, 255, 255))
    tx = MX + 118
    slot = (W - MX - tx) / len(TIMELINE)
    for tm, txt in TIMELINE:
        d.text((tx, y + 2), tm, font=F_TIME, fill=RED)
        tw = d.textlength(tm, font=F_TIME)
        d.text((tx + tw + 4, y + 2), txt, font=F_TL, fill=INK)
        tx += slot
    y += 16
    y = section_rule(d, y)

    # ---- 3 leads ----
    ly = y + 4
    for i, s in enumerate(LEADS):
        x = COLX[i]
        ILLOS[s["n"]](d, x, ly, CW, 48)
        tag_chip(d, x + 4, ly + 4, s["tag"], F_STAG)
        cert = s["cert"]
        cw = d.textlength(cert, font=F_STAG) + 10
        d.rectangle([x + CW - cw, ly + 4, x + CW, ly + 18], fill=NAVY)
        d.text((x + CW - cw + 5, ly + 6), cert, font=F_STAG, fill=(255, 255, 255))
        ky = ly + 52
        kicker_line(d, x, ky, s, F_KICK)
        hy = ky + 15
        for li, line in enumerate(wrap(d, s["head"], F_LEADH, CW, max_lines=2)):
            d.text((x, hy + li * 22), line, font=F_LEADH, fill=INK)
        dy = hy + 46
        for li, line in enumerate(wrap(d, s["deck"], F_DECK, CW, max_lines=3)):
            d.text((x, dy + li * 12), line, font=F_DECK, fill=DARKGREY)
    y = ly + 152

    y = section_rule(d, y)

    # ---- 6 medium stories, 2 rows x 3 ----
    my = y + 4
    for r in range(2):
        for c in range(3):
            s = MEDIUM[r * 3 + c]
            x = COLX[c]
            ry = my + r * 100
            ILLOS[s["n"]](d, x, ry, CW, 38)
            tag_chip(d, x + 4, ry + 4, s["tag"], F_STAG)
            ky = ry + 40
            kicker_line(d, x, ky, s, F_MKICK)
            hy = ky + 13
            for li, line in enumerate(wrap(d, s["head"], F_MHEAD, CW, max_lines=2)):
                d.text((x, hy + li * 16), line, font=F_MHEAD, fill=INK)
            dy = hy + 32
            for line in wrap(d, s["deck"], F_MDECK, CW, max_lines=1):
                d.text((x, dy), line, font=F_MDECK, fill=DARKGREY)
    y = my + 2 * 100

    # ---- 6 small stories, 2 rows x 3 ----
    sy = y + 2
    for r in range(2):
        for c in range(3):
            s = SMALL[r * 3 + c]
            x = COLX[c]
            ry = sy + r * 92
            ILLOS[s["n"]](d, x, ry, CW, 32)
            tag_chip(d, x + 4, ry + 4, s["tag"], F_STAG)
            ky = ry + 36
            kicker_line(d, x, ky, s, F_MKICK)
            hy = ky + 13
            for li, line in enumerate(wrap(d, s["head"], F_SHEAD, CW, max_lines=2)):
                d.text((x, hy + li * 15), line, font=F_SHEAD, fill=INK)
            dy = hy + 30
            for line in wrap(d, s["deck"], F_SDECK, CW, max_lines=1):
                d.text((x, dy), line, font=F_SDECK, fill=DARKGREY)
    y = sy + 2 * 92
    y = section_rule(d, y)

    # ---- map + 21 more stories ----
    my = y + 4
    map_w = 296
    map_h = 138
    text_c(d, MX + 148, my, "WHERE IT HAPPENED", F_SECT, INK)
    draw_map(d, MX, my + 16, map_w, map_h)
    lx = MX + map_w + 12
    text_c(d, lx + (W - MX - lx) / 2, my,
           "ALSO ON SUNDAY 22 NOVEMBER \u2014 21 MORE STORIES", F_SECT, INK)
    colw2 = (W - MX - lx - 24) / 3
    colx2 = [lx, lx + colw2 + 12, lx + 2 * (colw2 + 12)]
    for i, (n, region, text, src) in enumerate(BRIEFS):
        col = i // 7
        row = i % 7
        bx = colx2[col]
        by = my + 16 + row * 20
        full = "%d %s: %s (%s)" % (n, region, text, src)
        lines = wrap(d, full, F_BRIEF, colw2, max_lines=2)
        first = lines[0]
        word0, _, rest0 = first.partition(" ")
        d.text((bx, by), word0, font=F_BNUM, fill=RED)
        d.text((bx + d.textlength(word0, font=F_BNUM) + 2, by), rest0,
               font=F_BRIEF, fill=INK)
        if len(lines) > 1:
            d.text((bx, by + 11), lines[1], font=F_BRIEF, fill=INK)
    y = my + 16 + 7 * 20 + 2
    y = section_rule(d, y)

    # ---- DATE CHECK ----
    d.rectangle([MX, y + 4, W - MX, y + 56], outline=RED, width=2)
    d.rectangle([MX, y + 4, MX + 108, y + 56], fill=RED)
    d.text((MX + 8, y + 22), "DATE CHECK", font=F_DATE, fill=(255, 255, 255))
    body = DATE_CHECK.split("\u2014", 1)[1].strip()
    for li, line in enumerate(wrap(d, body, F_DATET, W - 2 * MX - 128, max_lines=4)):
        d.text((MX + 118, y + 8 + li * 12), line, font=F_DATET, fill=INK)
    y += 58

    # ---- sources + certainty ----
    d.text((MX, y + 2), SOURCES, font=F_SRC, fill=GREY)
    d.text((MX, y + 13), CERTAINTY, font=F_SRC, fill=GREY)
    y += 24

    # ---- bottom navy bar ----
    d.rectangle([0, H - 24, W, H], fill=NAVY)
    d.text((MX, H - 17), "THE WORLD IN ONE DAY", font=F_BAR, fill=(255, 255, 255))
    d.text((W - MX, H - 16), "SUNDAY 22 NOVEMBER 2026 \u00b7 ONE PAGE",
           font=F_BAR2, fill=(210, 216, 235), anchor="ra")
    return img, y


def main():
    img, end_y = render()
    print("content ends at y =", end_y, "of", H)
    out = os.path.join(HERE, "entry.png")
    quality = 88
    while True:
        img.save(out, format="JPEG", quality=quality, optimize=True,
                 progressive=False)
        size = os.path.getsize(out)
        print("quality", quality, "->", size, "bytes")
        if size <= 1048576 or quality <= 60:
            break
        quality -= 6
    print("wrote", out, img.size, size, "bytes")


if __name__ == "__main__":
    main()
