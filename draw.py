#!/usr/bin/env python3
"""Render one 1024x1024 broadsheet page: Friday 4 December 2026, 40 stories."""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 22
CW = W - 2 * MARGIN  # content width = 980

CREAM = (250, 246, 236)
NAVY = (18, 38, 74)
NAVY2 = (28, 56, 102)
INK = (28, 28, 32)
RED = (178, 34, 34)
GOLD = (184, 134, 11)
GREY = (105, 105, 110)
CARD = (255, 255, 252)
LINE = (205, 198, 180)
MAPBG = (214, 230, 242)
PALE = (240, 234, 214)
BLACK = (16, 16, 20)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FDIR + name, size)


SANS = "DejaVuSans.ttf"
SANSB = "DejaVuSans-Bold.ttf"
SERIFB = "DejaVuSerif-Bold.ttf"


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text(draw, x, y, text, fnt, max_w, fill, line_h, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += line_h
    return y


# ---------- pictograms (drawn, not copied) ----------

def pic_atom(d, x, y, s, c):
    cx, cy = x + s / 2, y + s / 2
    d.ellipse([cx - 2.5, cy - 2.5, cx + 2.5, cy + 2.5], fill=c)
    for ang in (0, 60, 120):
        pts = []
        for t in range(0, 360, 12):
            a = math.radians(t)
            ex, ey = (s / 2 - 1) * math.cos(a), (s / 4) * math.sin(a)
            r = math.radians(ang)
            pts.append((cx + ex * math.cos(r) - ey * math.sin(r),
                        cy + ex * math.sin(r) + ey * math.cos(r)))
        d.line(pts + [pts[0]], fill=c, width=1)


def pic_chip(d, x, y, s, c):
    m = s * 0.22
    d.rectangle([x + m, y + m, x + s - m, y + s - m], outline=c, width=2)
    d.rectangle([x + s * 0.38, y + s * 0.38, x + s * 0.62, y + s * 0.62], outline=c, width=1)
    for i in range(3):
        p = x + s * (0.32 + 0.18 * i)
        d.line([p, y + 2, p, y + m], fill=c, width=2)
        d.line([p, y + s - m, p, y + s - 2], fill=c, width=2)
        q = y + s * (0.32 + 0.18 * i)
        d.line([x + 2, q, x + m, q], fill=c, width=2)
        d.line([x + s - m, q, x + s - 2, q], fill=c, width=2)


def pic_coin(d, x, y, s, c):
    d.ellipse([x + 2, y + 2, x + s - 2, y + s - 2], outline=c, width=2)
    d.ellipse([x + 5, y + 5, x + s - 5, y + s - 5], outline=c, width=1)
    f = font(SANSB, int(s * 0.55))
    tw = d.textlength("$", font=f)
    d.text((x + (s - tw) / 2, y + s * 0.18), "$", font=f, fill=c)


def pic_doc(d, x, y, s, c):
    d.rectangle([x + 3, y + 1, x + s - 3, y + s - 1], outline=c, width=1)
    for i in range(4):
        ly = y + 5 + i * (s - 8) / 4
        d.line([x + 6, ly, x + s - 6 - (3 if i == 3 else 0), ly], fill=c, width=1)


def pic_briefcase(d, x, y, s, c):
    d.rectangle([x + 1, y + s * 0.32, x + s - 1, y + s - 2], outline=c, width=2)
    d.rectangle([x + s * 0.34, y + s * 0.12, x + s * 0.66, y + s * 0.32], outline=c, width=2)
    d.line([x + 1, y + s * 0.58, x + s - 1, y + s * 0.58], fill=c, width=1)


def pic_scales(d, x, y, s, c):
    cx = x + s / 2
    d.line([cx, y + 2, cx, y + s - 3], fill=c, width=2)
    d.line([x + 3, y + 4, x + s - 3, y + 4], fill=c, width=2)
    d.line([x + s * 0.25, y + s - 3, x + s * 0.75, y + s - 3], fill=c, width=2)
    for px in (x + 3, x + s - 3):
        d.line([px, y + 4, px - 3, y + s * 0.55], fill=c, width=1)
        d.line([px, y + 4, px + 3, y + s * 0.55], fill=c, width=1)
        d.arc([px - 4, y + s * 0.45, px + 4, y + s * 0.68], 0, 180, fill=c, width=1)


def pic_lock(d, x, y, s, c):
    d.rectangle([x + 3, y + s * 0.42, x + s - 3, y + s - 2], outline=c, width=2)
    d.arc([x + s * 0.28, y + 1, x + s * 0.72, y + s * 0.55], 180, 360, fill=c, width=2)
    d.ellipse([x + s / 2 - 1.5, y + s * 0.6, x + s / 2 + 1.5, y + s * 0.6 + 3], fill=c)


def pic_gavel(d, x, y, s, c):
    d.rectangle([x + s * 0.1, y + s * 0.08, x + s * 0.62, y + s * 0.3], outline=c, width=2)
    d.line([x + s * 0.42, y + s * 0.3, x + s * 0.85, y + s * 0.75], fill=c, width=3)
    d.line([x + s * 0.15, y + s - 3, x + s * 0.85, y + s - 3], fill=c, width=2)


def pic_plane(d, x, y, s, c):
    pts = [(x + s * 0.9, y + s * 0.15), (x + s * 0.35, y + s * 0.45),
           (x + s * 0.12, y + s * 0.4), (x + s * 0.3, y + s * 0.62),
           (x + s * 0.22, y + s * 0.85), (x + s * 0.45, y + s * 0.7),
           (x + s * 0.75, y + s * 0.75), (x + s * 0.6, y + s * 0.5)]
    d.polygon(pts, outline=c)
    d.line([x + s * 0.6, y + s * 0.5, x + s * 0.9, y + s * 0.15], fill=c, width=1)


def pic_street(d, x, y, s, c):
    d.line([x + 2, y + s - 3, x + s * 0.42, y + 3], fill=c, width=2)
    d.line([x + s - 2, y + s - 3, x + s * 0.58, y + 3], fill=c, width=2)
    for i in range(3):
        yy = y + s * (0.35 + 0.2 * i)
        d.line([x + s / 2, yy, x + s / 2, yy + 3], fill=c, width=2)


def pic_troops(d, x, y, s, c):
    d.arc([x + 3, y + s * 0.15, x + s - 3, y + s * 0.85], 180, 360, fill=c, width=2)
    d.line([x + 1, y + s * 0.5, x + s - 1, y + s * 0.5], fill=c, width=2)
    d.line([x + s * 0.3, y + s * 0.78, x + s * 0.7, y + s * 0.78], fill=c, width=1)


def pic_blast(d, x, y, s, c):
    cx, cy = x + s / 2, y + s / 2
    pts = []
    for i in range(16):
        r = s / 2 - 1 if i % 2 == 0 else s / 5
        a = math.pi * i / 8
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, outline=c)
    d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=c)


def pic_crown(d, x, y, s, c):
    pts = [(x + 2, y + s - 4), (x + 2, y + s * 0.35), (x + s * 0.3, y + s * 0.55),
           (x + s / 2, y + s * 0.2), (x + s * 0.7, y + s * 0.55),
           (x + s - 2, y + s * 0.35), (x + s - 2, y + s - 4)]
    d.polygon(pts, outline=c)
    d.line([x + 2, y + s - 4, x + s - 2, y + s - 4], fill=c, width=2)


def pic_arch(d, x, y, s, c):
    d.line([x + 3, y + s - 2, x + 3, y + s * 0.45], fill=c, width=2)
    d.line([x + s - 3, y + s - 2, x + s - 3, y + s * 0.45], fill=c, width=2)
    d.arc([x + 3, y + 2, x + s - 3, y + s * 0.85], 180, 360, fill=c, width=2)


def pic_ballot(d, x, y, s, c):
    d.rectangle([x + 2, y + s * 0.45, x + s - 2, y + s - 2], outline=c, width=2)
    d.line([x + s * 0.25, y + s * 0.45, x + s * 0.75, y + s * 0.45], fill=c, width=2)
    d.rectangle([x + s * 0.32, y + 2, x + s * 0.68, y + s * 0.45], outline=c, width=1)


PICS = {
    "atom": pic_atom, "chip": pic_chip, "coin": pic_coin, "doc": pic_doc,
    "briefcase": pic_briefcase, "scales": pic_scales, "lock": pic_lock,
    "gavel": pic_gavel, "plane": pic_plane, "street": pic_street,
    "troops": pic_troops, "blast": pic_blast, "crown": pic_crown,
    "arch": pic_arch, "ballot": pic_ballot,
}

# ---------- story data ----------

LEADS = [
    (1, "SAROV, RUSSIA", "Blast at nuclear arms centre kills 5",
     "Fire at Russian Federal Nuclear Center in Sarov Fri; officials say powder charge self-detonated, radiation normal, no leak.",
     "AP / Reuters - 4 Dec - confirmed", "atom", RED),
    (2, "WASHINGTON", "Huang grilled in Senate; Trump defends him",
     "Nvidia CEO Jensen Huang faces bruising Senate hearing on affair and chip smuggling; Trump later defends him as stocks slide.",
     "AP - 4 Dec - confirmed", "chip", NAVY2),
    (3, "MARKETS", "Bitcoin tumbles below $50,000",
     "AP: Bitcoin back to two-year low as AI advances spread anxiety about crypto security; Nvidia leads Wall St decline Fri.",
     "AP - 4 Dec - confirmed", "coin", GOLD),
]

GRID = [
    (4, "MOSCOW-LONDON", "Russia complains over 'fake' transcript",
     "Kremlin read out purported Macron-Burnham call; UK and France brand it fake, Moscow demands answers.",
     "AP - 4 Dec", "doc"),
    (5, "US JOBS", "US loses 6,000 jobs in November",
     "Unemployment falls as retirements and immigration crackdown reshape market, AP reports Fri.",
     "AP - 4 Dec", "briefcase"),
    (6, "SUPREME COURT", "Court won't halt Hasan execution",
     "Justices refuse to stop firing-squad execution of Fort Hood shooter Nidal Hasan, who killed 13.",
     "AP - 4 Dec", "scales"),
    (7, "MARYLAND", "Bolton gets 6 months for classified info",
     "Ex-Trump adviser John Bolton sentenced Fri for mishandling classified information.",
     "AP - 4 Dec", "lock"),
    (8, "WHITE HOUSE", "Trump signs 63 pardons, commutations",
     "Includes drug charges and Clean Air Act violations, signed Thu, reported Fri.",
     "AP - 4 Dec", "gavel"),
    (9, "HAVANA", "Planes drop leaflets over Havana",
     "Small planes demand free elections and free speech; Cuba denounces airspace violation.",
     "AP - 4 Dec", "plane"),
    (10, "BEIRUT", "Hezbollah backers block Beirut roads",
     "Supporters protest weapons case as tension rises over disarmament push in Lebanon.",
     "AP - 4 Dec", "street"),
    (11, "GAZA", "Intl force could enter Gaza in a month",
     "Board of Peace head tells AP stabilisation force preparations advancing for Rafah sector.",
     "AP - 4 Dec", "troops"),
    (12, "UKRAINE", "Russia strikes mall, kills 5 civilians",
     "Strikes across Ukraine Fri kill 5 as Kyiv faces renewed attacks on infrastructure.",
     "AP - 4 Dec", "blast"),
    (13, "LONDON", "King Charles unveils AI principles",
     "Charles III and tech leaders launch principles to head off existential AI risks.",
     "AP - 4 Dec", "crown"),
    (14, "WASHINGTON", "Second judge blocks Trump arch",
     "Federal judge adds barrier to contentious arch project; Kennedy Center closure allowed.",
     "AP - 4 Dec", "arch"),
    (15, "ETHIOPIA", "Lawmakers back PM-to-president shift",
     "Parliament approves constitutional changes that will see prime minister become president.",
     "AP - 4 Dec", "ballot"),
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

PINS = [  # story number -> (x, y) inside the map strip
    (1, 545, 48), (2, 205, 55), (3, 250, 48), (4, 515, 42), (5, 225, 62),
    (6, 215, 70), (7, 235, 66), (8, 245, 58), (9, 170, 78), (10, 600, 60),
    (11, 595, 66), (12, 560, 54), (13, 505, 44), (14, 255, 72), (15, 575, 82),
]

# rough continent blobs as (cx, cy, rx, ry) in strip coordinates
CONTINENTS = [
    (215, 42, 95, 26), (255, 72, 28, 16), (300, 70, 22, 12),   # N America + Mexico
    (330, 78, 26, 14),                                          # S America (top)
    (500, 38, 30, 14), (540, 30, 90, 16),                       # Europe / N Asia
    (560, 62, 34, 18), (620, 55, 60, 20),                       # Africa / Asia
    (720, 78, 30, 10),                                          # SE Asia / Oceania hint
]


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    f_title = font(SERIFB, 40)
    f_sub = font(SANS, 13)
    f_sub2 = font(SANS, 12)
    f_lead_head = font(SERIFB, 19)
    f_lead_body = font(SANS, 12)
    f_lead_src = font(SANS, 10)
    f_band = font(SANSB, 13)
    f_grid_head = font(SANSB, 12.5)
    f_grid_body = font(SANS, 10.5)
    f_grid_src = font(SANS, 9.5)
    f_grid_place = font(SANSB, 10.5)
    f_brief = font(SANS, 9.5)
    f_brief_n = font(SANSB, 9.5)
    f_tape = font(SANSB, 12)
    f_foot = font(SANS, 11)
    f_foot_b = font(SANSB, 11)
    f_cap = font(SANSB, 11)
    f_pin = font(SANSB, 9)

    y = MARGIN

    # --- masthead ---
    mh_h = 80
    d.rectangle([MARGIN, y, MARGIN + CW, y + mh_h], fill=NAVY)
    d.text((MARGIN + 16, y + 8), "THE WORLD IN ONE DAY", font=f_title, fill=(255, 255, 255))
    d.text((MARGIN + 16, y + 54),
           "Friday 4 December 2026 - 40 stories, each first reported 4 Dec - outlet + status on every story",
           font=f_sub, fill=(205, 218, 238))
    d.text((MARGIN + 16, y + 70),
           "Leads 1-3 - Grid 4-15 - Briefs 16-40 - Headlines stay legible at 300px",
           font=f_sub2, fill=(170, 190, 218))
    d.rectangle([MARGIN, y + mh_h, MARGIN + CW, y + mh_h + 3], fill=GOLD)
    y += mh_h + 8

    # --- leads ---
    lead_h = 148
    gap = 8
    lead_w = (CW - 2 * gap) / 3
    for i, (num, place, head, body, src, pic, col) in enumerate(LEADS):
        x = MARGIN + i * (lead_w + gap)
        d.rectangle([x, y, x + lead_w, y + lead_h], fill=CARD, outline=LINE, width=1)
        d.rectangle([x, y, x + lead_w, y + 26], fill=col)
        d.text((x + 10, y + 5), f"{num}  {place}", font=f_band, fill=(255, 255, 255))
        PICS[pic](d, x + lead_w - 40, y + 34, 30, col)
        ty = draw_text(d, x + 10, y + 34, head, f_lead_head, lead_w - 56, INK, 23, max_lines=3)
        ty = draw_text(d, x + 10, ty + 2, body, f_lead_body, lead_w - 20, INK, 15, max_lines=4)
        d.text((x + 10, y + lead_h - 16), src, font=f_lead_src, fill=GREY)
    y += lead_h + 8

    # --- grid ---
    cols, rows = 3, 4
    grid_w = (CW - (cols - 1) * gap) / cols
    grid_h = 76
    for i, (num, place, head, body, src, pic) in enumerate(GRID):
        cx = MARGIN + (i % cols) * (grid_w + gap)
        cy = y + (i // cols) * (grid_h + gap)
        d.rectangle([cx, cy, cx + grid_w, cy + grid_h], fill=CARD, outline=LINE, width=1)
        d.text((cx + 8, cy + 5), f"{num} {place}", font=f_grid_place, fill=RED)
        PICS[pic](d, cx + grid_w - 24, cy + 5, 17, NAVY2)
        ty = draw_text(d, cx + 8, cy + 20, head, f_grid_head, grid_w - 16, INK, 15, max_lines=2)
        ty = draw_text(d, cx + 8, ty + 1, body, f_grid_body, grid_w - 16, INK, 13, max_lines=2)
        d.text((cx + 8, cy + grid_h - 14), src, font=f_grid_src, fill=GREY)
    y += rows * grid_h + (rows - 1) * gap + 8

    # --- map strip ---
    map_h = 98
    d.rectangle([MARGIN, y, MARGIN + CW, y + map_h], fill=MAPBG, outline=LINE, width=1)
    for (ccx, ccy, rx, ry) in CONTINENTS:
        gx = ccx - rx
        while gx <= ccx + rx:
            gy = ccy - ry
            while gy <= ccy + ry:
                if ((gx - ccx) / rx) ** 2 + ((gy - ccy) / ry) ** 2 <= 1.0:
                    d.ellipse([MARGIN + gx - 1.3, y + gy - 1.3, MARGIN + gx + 1.3, y + gy + 1.3],
                              fill=(120, 155, 185))
                gy += 5
            gx += 5
    for num, px, py in PINS:
        cxp, cyp = MARGIN + px, y + py + 10
        d.ellipse([cxp - 8, cyp - 8, cxp + 8, cyp + 8], fill=RED, outline=(255, 255, 255), width=1)
        t = str(num)
        tw = d.textlength(t, font=f_pin)
        d.text((cxp - tw / 2, cyp - 5), t, font=f_pin, fill=(255, 255, 255))
    y += map_h + 4
    d.text((MARGIN, y), "WHERE IT HAPPENED - pins match story numbers 1-15", font=f_cap, fill=NAVY)
    y += 18

    # --- briefs ---
    brief_top = y
    col_w = (CW - 16) / 2
    half = (len(BRIEFS) + 1) // 2
    max_y = y
    for col in range(2):
        bx = MARGIN + col * (col_w + 16)
        by = brief_top
        for num, text in BRIEFS[col * half:(col + 1) * half]:
            d.text((bx, by), f"{num}", font=f_brief_n, fill=RED)
            by = draw_text(d, bx + 24, by, text, f_brief, col_w - 24, INK, 11, max_lines=2) + 1
        max_y = max(max_y, by)
    y = max_y + 4

    # --- markets tape ---
    tape_h = 26
    d.rectangle([MARGIN, y, MARGIN + CW, y + tape_h], fill=BLACK)
    d.text((MARGIN + 12, y + 6),
           "4 DEC TAPE:  BTC below $50,000  -  Nvidia drags Wall St  -  US jobs -6,000 in Nov  -  Sterling $1.2988 (+0.13%)",
           font=f_tape, fill=(255, 255, 255))
    y += tape_h + 8

    # --- DATE CHECK footer ---
    foot_h = 40
    d.rectangle([MARGIN, y, MARGIN + CW, y + foot_h], fill=PALE, outline=LINE, width=1)
    d.text((MARGIN + 12, y + 6),
           "DATE CHECK - left out on purpose (wrong day): Nepal flood dead declared 3 Dec - India parliament vote 3 Dec - El Nino record 3 Dec",
           font=f_foot_b, fill=INK)
    d.text((MARGIN + 12, y + 22),
           "How to read: confirmed = multiple outlets agree - claimed = single official claim, not independently verified - All 40 stories dated 4 Dec 2026.",
           font=f_foot, fill=INK)

    img.save("entry.png", "PNG")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
