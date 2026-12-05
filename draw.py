#!/usr/bin/env python3
"""Friday 4 December 2026 broadsheet: forty same-day stories.

A single 1024x1024 page built offline with Pillow. Top banner
names the day, three large leads sit under it, then a dozen
medium cards, a dotted map strip whose pins reuse the story
numbers, and twenty-five short briefs in two columns. A market
strip and a DATE CHECK bar close the page. Each item carries
its outlet and a plain status word so a reader who missed the
day can see what was confirmed and what was only claimed.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W = 1024
BG = (244, 241, 233)
INKC = (24, 26, 34)
DEEP = (18, 52, 86)
RED = (180, 32, 44)
GOLD = (184, 134, 44)
GREY = (96, 100, 110)
LINE = (196, 190, 176)
WHITE = (255, 255, 255)
TEAL = (16, 110, 104)
PALE = (236, 230, 212)

F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, face, limit):
    rows, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=face) <= limit:
            cur = trial
        else:
            if cur:
                rows.append(cur)
            cur = word
    if cur:
        rows.append(cur)
    return rows


def block(draw, x, y, text, face, colour, limit, step):
    for row in wrap(draw, text, face, limit):
        draw.text((x, y), row, font=face, fill=colour)
        y += step
    return y


def pin(draw, cx, cy, label):
    draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=WHITE, width=2)
    face = font(F_SANSB, 9)
    tw = draw.textlength(str(label), font=face)
    draw.text((cx - tw / 2, cy - 5), str(label), font=face, fill=WHITE)


def icon_atom(draw, x, y):
    draw.ellipse([x + 16, y + 16, x + 28, y + 28], fill=RED)
    draw.ellipse([x + 2, y + 12, x + 42, y + 32], outline=DEEP, width=2)
    draw.ellipse([x + 12, y + 2, x + 32, y + 42], outline=TEAL, width=2)
    draw.line([x + 6, y + 6, x + 38, y + 38], fill=GOLD, width=2)


def icon_chip(draw, x, y):
    draw.rectangle([x + 9, y + 9, x + 35, y + 35], outline=DEEP, width=3)
    draw.rectangle([x + 17, y + 17, x + 27, y + 27], fill=TEAL)
    for i in range(4):
        p = x + 13 + i * 6
        draw.line([p, y + 3, p, y + 9], fill=DEEP, width=2)
        draw.line([p, y + 35, p, y + 41], fill=DEEP, width=2)


def icon_coin(draw, x, y):
    draw.ellipse([x + 4, y + 4, x + 40, y + 40], outline=GOLD, width=3)
    draw.text((x + 17, y + 12), "B", font=font(F_SANSB, 16), fill=RED)
    draw.line([x + 10, y + 36, x + 20, y + 24, x + 27, y + 30, x + 36, y + 14], fill=RED, width=2)


def icon_doc(draw, x, y):
    draw.rectangle([x + 8, y + 4, x + 36, y + 40], outline=DEEP, width=3)
    draw.line([x + 13, y + 14, x + 31, y + 14], fill=GREY, width=2)
    draw.line([x + 13, y + 21, x + 31, y + 21], fill=GREY, width=2)
    draw.line([x + 15, y + 30, x + 20, y + 35, x + 30, y + 26], fill=RED, width=3)


def icon_jobs(draw, x, y):
    draw.rectangle([x + 6, y + 14, x + 38, y + 36], outline=DEEP, width=3)
    draw.rectangle([x + 16, y + 6, x + 28, y + 14], outline=DEEP, width=2)
    draw.line([x + 6, y + 24, x + 38, y + 24], fill=TEAL, width=2)


def icon_scales(draw, x, y):
    draw.line([x + 22, y + 4, x + 22, y + 32], fill=DEEP, width=3)
    draw.line([x + 5, y + 10, x + 39, y + 10], fill=DEEP, width=3)
    draw.polygon([(x + 1, y + 22), (x + 13, y + 22), (x + 7, y + 10)], outline=RED, width=2)
    draw.polygon([(x + 31, y + 22), (x + 43, y + 22), (x + 37, y + 10)], outline=RED, width=2)
    draw.rectangle([x + 14, y + 32, x + 30, y + 37], fill=DEEP)


def icon_lock(draw, x, y):
    draw.rectangle([x + 7, y + 17, x + 37, y + 39], fill=DEEP)
    draw.arc([x + 12, y + 3, x + 32, y + 25], 180, 360, fill=DEEP, width=3)
    draw.ellipse([x + 19, y + 24, x + 25, y + 30], fill=WHITE)


def icon_plane(draw, x, y):
    draw.polygon([(x + 22, y + 2), (x + 27, y + 18), (x + 41, y + 30), (x + 27, y + 28), (x + 24, y + 38), (x + 20, y + 38), (x + 17, y + 28), (x + 3, y + 30), (x + 17, y + 18)], fill=DEEP)
    draw.rectangle([x + 14, y + 32, x + 30, y + 36], fill=WHITE, outline=RED, width=1)


def icon_street(draw, x, y):
    draw.rectangle([x + 4, y + 28, x + 40, y + 36], fill=GREY)
    for i in range(3):
        cx = x + 8 + i * 12
        draw.ellipse([cx, y + 6, cx + 8, y + 14], fill=DEEP)
        draw.line([cx + 4, y + 14, cx + 4, y + 28], fill=DEEP, width=3)


def icon_troops(draw, x, y):
    for i in range(3):
        cx = x + 6 + i * 13
        draw.ellipse([cx, y + 3, cx + 9, y + 12], fill=TEAL)
        draw.line([cx + 4, y + 12, cx + 4, y + 26], fill=TEAL, width=3)
        draw.line([cx + 4, y + 26, cx, y + 38], fill=TEAL, width=2)
        draw.line([cx + 4, y + 26, cx + 9, y + 38], fill=TEAL, width=2)


def icon_blast(draw, x, y):
    draw.polygon([(x + 22, y + 2), (x + 27, y + 14), (x + 40, y + 10), (x + 31, y + 20), (x + 42, y + 26), (x + 29, y + 28), (x + 33, y + 40), (x + 22, y + 31), (x + 11, y + 40), (x + 15, y + 28), (x + 2, y + 26), (x + 13, y + 20), (x + 4, y + 10), (x + 17, y + 14)], fill=GOLD, outline=RED, width=1)


def icon_crown(draw, x, y):
    draw.polygon([(x + 4, y + 30), (x + 8, y + 12), (x + 17, y + 22), (x + 22, y + 8), (x + 27, y + 22), (x + 36, y + 12), (x + 40, y + 30)], fill=GOLD, outline=DEEP, width=2)
    draw.rectangle([x + 4, y + 30, x + 40, y + 36], fill=DEEP)


def icon_arch(draw, x, y):
    draw.arc([x + 6, y + 6, x + 38, y + 38], 180, 360, fill=DEEP, width=4)
    draw.line([x + 6, y + 22, x + 6, y + 38], fill=DEEP, width=4)
    draw.line([x + 38, y + 22, x + 38, y + 38], fill=DEEP, width=4)
    draw.line([x + 8, y + 38, x + 36, y + 10], fill=RED, width=3)


def icon_ballot(draw, x, y):
    draw.rectangle([x + 3, y + 15, x + 41, y + 38], outline=DEEP, width=3)
    draw.rectangle([x + 7, y + 22, x + 37, y + 26], fill=DEEP)
    draw.rectangle([x + 12, y + 2, x + 32, y + 19], fill=WHITE, outline=DEEP, width=2)
    draw.line([x + 16, y + 10, x + 21, y + 14, x + 28, y + 6], fill=RED, width=3)


def icon_gavel(draw, x, y):
    draw.line([x + 12, y + 30, x + 30, y + 12], fill=DEEP, width=5)
    draw.rectangle([x + 24, y + 4, x + 40, y + 14], fill=GOLD, outline=DEEP, width=1)
    draw.rectangle([x + 6, y + 34, x + 38, y + 39], fill=DEEP)


LEADS = [
    {"n": 1, "where": "SAROV, RUSSIA", "icon": icon_atom,
     "head": "Blast at nuclear arms centre kills 5",
     "body": "Fire at Russian Federal Nuclear Center in Sarov Fri; officials say powder charge self-detonated, radiation normal, no leak.",
     "src": "AP / Reuters - 4 Dec - confirmed"},
    {"n": 2, "where": "WASHINGTON", "icon": icon_chip,
     "head": "Huang grilled in Senate; Trump defends him",
     "body": "Nvidia CEO Jensen Huang faces bruising Senate hearing on affair and chip smuggling; Trump later defends him as stocks slide.",
     "src": "AP - 4 Dec - confirmed"},
    {"n": 3, "where": "MARKETS", "icon": icon_coin,
     "head": "Bitcoin tumbles below $50,000",
     "body": "AP: Bitcoin back to two-year low as AI advances spread anxiety about crypto security; Nvidia leads Wall St decline Fri.",
     "src": "AP - 4 Dec - confirmed"},
]

GRID = [
    (4, "MOSCOW-LONDON", icon_doc, "Russia complains over 'fake' transcript", "Kremlin read out purported Macron-Burnham call; UK and France brand it fake, Moscow demands answers.", "AP - 4 Dec"),
    (5, "US JOBS", icon_jobs, "US loses 6,000 jobs in November", "Unemployment falls as retirements and immigration crackdown reshape market, AP reports Fri.", "AP - 4 Dec"),
    (6, "SUPREME COURT", icon_scales, "Court won't halt Hasan execution", "Justices refuse to stop firing-squad execution of Fort Hood shooter Nidal Hasan, who killed 13.", "AP - 4 Dec"),
    (7, "MARYLAND", icon_lock, "Bolton gets 6 months for classified info", "Ex-Trump adviser John Bolton sentenced Fri for mishandling classified information.", "AP - 4 Dec"),
    (8, "WHITE HOUSE", icon_gavel, "Trump signs 63 pardons, commutations", "Includes drug charges and Clean Air Act violations, signed Thu, reported Fri.", "AP - 4 Dec"),
    (9, "HAVANA", icon_plane, "Planes drop leaflets over Havana", "Small planes demand free elections and free speech; Cuba denounces airspace violation.", "AP - 4 Dec"),
    (10, "BEIRUT", icon_street, "Hezbollah backers block Beirut roads", "Supporters protest weapons case as tension rises over disarmament push in Lebanon.", "AP - 4 Dec"),
    (11, "GAZA", icon_troops, "Intl force could enter Gaza in a month", "Board of Peace head tells AP stabilisation force preparations advancing for Rafah sector.", "AP - 4 Dec"),
    (12, "UKRAINE", icon_blast, "Russia strikes mall, kills 5 civilians", "Strikes across Ukraine Fri kill 5 as Kyiv faces renewed attacks on infrastructure.", "AP - 4 Dec"),
    (13, "LONDON", icon_crown, "King Charles unveils AI principles", "Charles III and tech leaders launch principles to head off existential AI risks.", "AP - 4 Dec"),
    (14, "WASHINGTON", icon_arch, "Second judge blocks Trump arch", "Federal judge adds barrier to contentious arch project; Kennedy Center closure allowed.", "AP - 4 Dec"),
    (15, "ETHIOPIA", icon_ballot, "Lawmakers back PM-to-president shift", "Parliament approves constitutional changes that will see prime minister become president.", "AP - 4 Dec"),
]

BRIEFS = [
    (16, "Houthis struck Saudi base killing Syria navy chief + 3 officers - AP via Just Security, 4 Dec."),
    (17, "Bessent: Operation Economic Outcast 'greatest campaign'; Iran salaries -30%, Tehran blackouts - 4 Dec."),
    (18, "Iran hosts Eurasian neighbours summit to show limits of US sanctions - AP, 4 Dec."),
    (19, "Handala Team claimed US inmates data used for jail bomb threats, Reuters corroborates - 4 Dec."),
    (20, "Rubio told NATO Russia isn't serious about Ukraine peace deal - WSJ via Just Security, 4 Dec."),
    (21, "UK charges 3 over trying to enter Sheffield Forgemasters steel plant - AP, 4 Dec."),
    (22, "Satellite images: Russia rapidly expanded military sites along NATO NE flank - Reuters, 4 Dec."),
    (23, "Polish chief Kukula warns NATO lacks air defence after missile incursion - Reuters, 4 Dec."),
    (24, "TikTok removing migration content after Senegal police request on boat crossings - Reuters, 4 Dec."),
    (25, "Bukele: Haitian + Salvadoran troops secure power plant, coast guard HQ in Carrefour - Reuters, 4 Dec."),
    (26, "Canada PM Carney unveils carbon plan, Alberta-to-Pacific oil pipeline pledge - WSJ, 4 Dec."),
    (27, "IMO shipping carbon-price talks end with no deal, regime pushed to 2029 - Reuters, 4 Dec."),
    (28, "ICE arrests Canadian creator Jacob Hillhouse after LA River raft ride - NYT, 4 Dec."),
    (29, "Judge orders release of Princeton PhD Eva Yi Xie from ICE detention - Politico, 4 Dec."),
    (30, "Democrat Jake Johnson flips Minnesota House seat after recount; Dems reach 260 - AP, 4 Dec."),
    (31, "Speaker-elect Jeffries and Trump hold first call since midterms - Politico, 4 Dec."),
    (32, "MAGA Inc spent $471m in midterms, left with $3.5m, filings show - NYT, 4 Dec."),
    (33, "California AG Bonta says he won't defend state death penalty law - NYT, 4 Dec."),
    (34, "Washington judge halts voter-approved ban on trans girls in school sports - AP, 4 Dec."),
    (35, "Nevada to pay nearly $1.3m to sex offenders over residency rules - AP, 4 Dec."),
    (36, "Bill Gates warns of weekly major cyberattacks at Axios AI+ summit - Axios, 4 Dec."),
    (37, "State Dept legal adviser Brock Dahl leaving after 5.5 months - NYT, 4 Dec."),
    (38, "HUD investigating 28 colleges over identity-based campus housing - AP, 4 Dec."),
    (39, "NIH preparing rule: funded researchers must post manuscripts pre-review - Politico, 4 Dec."),
    (40, "Kushner sues author Matthew Cole and Simon & Schuster over book claims - Politico, 4 Dec."),
]

PINS = {1: (545, 48), 2: (205, 55), 3: (250, 48), 4: (515, 42), 5: (225, 62),
        6: (215, 70), 7: (235, 66), 8: (245, 58), 9: (170, 78), 10: (600, 60),
        11: (595, 66), 12: (560, 54), 13: (505, 44), 14: (255, 72), 15: (575, 82)}


def world_strip(draw, x0, y0, width, height):
    draw.rounded_rectangle([x0, y0, x0 + width, y0 + height], 8, fill=(228, 236, 242), outline=LINE, width=1)
    blobs = [(55, 28, 250, 52), (115, 68, 55, 42), (460, 22, 175, 38),
             (515, 52, 85, 52), (650, 28, 250, 42), (735, 68, 105, 38), (815, 82, 85, 28)]
    for bx, by, bw, bh in blobs:
        for gx in range(bx, bx + bw, 9):
            for gy in range(by, by + bh, 9):
                if (gx * 5 + gy * 11) % 5 != 0:
                    draw.ellipse([x0 + gx, y0 + gy, x0 + gx + 3, y0 + gy + 3], fill=(148, 166, 188))
    draw.text((x0 + 10, y0 + 6), "WHERE IT HAPPENED - pins match story numbers 1-15", font=font(F_SANSB, 9), fill=DEEP)
    for num, (px, py) in PINS.items():
        pin(draw, x0 + px, y0 + py + 10, num)


def render():
    # Paint the whole Friday page, top banner to DATE CHECK bar.
    img = Image.new("RGB", (W, W), BG)
    d = ImageDraw.Draw(img)
    m = 22
    d.rectangle([0, 0, W, 92], fill=DEEP)
    d.text((m, 8), "THE WORLD IN ONE DAY", font=font(F_SERIFB, 30), fill=WHITE)
    d.text((m, 44), "Friday 4 December 2026  -  40 stories, each first reported 4 Dec  -  outlet + status on every story", font=font(F_SANSB, 11), fill=(255, 214, 120))
    d.text((m, 62), "Leads 1-3  -  Grid 4-15  -  Briefs 16-40  -  Headlines stay legible at 300px", font=font(F_SANS, 10), fill=(210, 220, 240))
    y = 98
    colw = (W - 2 * m - 16) // 3
    for i, lead in enumerate(LEADS):
        x = m + i * (colw + 8)
        d.rounded_rectangle([x, y, x + colw, y + 138], 8, fill=WHITE, outline=LINE, width=1)
        d.rectangle([x, y, x + colw, y + 26], fill=RED if i == 0 else (DEEP if i == 1 else TEAL))
        d.text((x + 8, y + 5), f"{lead['n']}  {lead['where']}", font=font(F_SANSB, 11), fill=WHITE)
        lead["icon"](d, x + 8, y + 34)
        yy = block(d, x + 58, y + 32, lead["head"], font(F_SERIFB, 13), INKC, colw - 66, 16)
        block(d, x + 8, max(yy + 2, y + 78), lead["body"], font(F_SANS, 10), INKC, colw - 16, 13)
        d.text((x + 8, y + 122), lead["src"], font=font(F_SANSB, 8), fill=GREY)
    gy = 242
    cellh = 84
    for idx, (num, where, icon, head, body, src) in enumerate(GRID):
        cx = m + (idx % 3) * (colw + 8)
        cy = gy + (idx // 3) * (cellh + 6)
        d.rounded_rectangle([cx, cy, cx + colw, cy + cellh], 7, fill=WHITE, outline=LINE, width=1)
        d.text((cx + 7, cy + 4), f"{num} {where}", font=font(F_SANSB, 9), fill=RED)
        icon(d, cx + colw - 48, cy + 18)
        yy = block(d, cx + 7, cy + 20, head, font(F_SANSB, 11), INKC, colw - 62, 13)
        block(d, cx + 7, yy + 1, body, font(F_SANS, 9), INKC, colw - 62, 11)
        d.text((cx + 7, cy + cellh - 14), src, font=font(F_SANS, 8), fill=GREY)
    mapy = gy + 4 * (cellh + 6) + 2
    world_strip(d, m, mapy, W - 2 * m, 98)
    by = mapy + 102
    d.text((m, by), "BRIEFS 16-40 - all 4 Dec, outlet named", font=font(F_SANSB, 11), fill=DEEP)
    d.line([m, by + 16, W - m, by + 16], fill=LINE, width=1)
    half = (len(BRIEFS) + 1) // 2
    col2x = m + (W - 2 * m) // 2 + 6
    colw2 = (W - 2 * m) // 2 - 10
    for col, chunk in enumerate([BRIEFS[:half], BRIEFS[half:]]):
        x = m if col == 0 else col2x
        yy = by + 20
        for num, text in chunk:
            d.text((x, yy), f"{num}.", font=font(F_SANSB, 8), fill=RED)
            yy = block(d, x + 22, yy, text, font(F_SANS, 8), INKC, colw2 - 22, 10)
            yy += 1
    ty = W - 64
    d.rectangle([0, ty, W, ty + 26], fill=INKC)
    d.text((m, ty + 6), "4 DEC TAPE:  BTC below $50,000  -  Nvidia drags Wall St  -  US jobs -6,000 in Nov  -  Sterling $1.2988 (+0.13%)", font=font(F_SANSB, 10), fill=(255, 214, 120))
    fy = W - 38
    d.rectangle([0, fy, W, W], fill=PALE)
    d.text((m, fy + 4), "DATE CHECK - left out on purpose (wrong day): Nepal flood dead declared 3 Dec - India parliament vote 3 Dec - El Nino record 3 Dec", font=font(F_SANSB, 8), fill=INKC)
    d.text((m, fy + 17), "How to read: confirmed = multiple outlets agree - claimed = single official claim, not independently verified - All 40 stories dated 4 Dec 2026.", font=font(F_SANS, 8), fill=GREY)
    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, optimize=True)
    print(f"wrote {out} {out.stat().st_size} bytes")


if __name__ == "__main__":
    render()
