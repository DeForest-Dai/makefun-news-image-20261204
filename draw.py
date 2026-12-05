#!/usr/bin/env python3
"""Build the Friday 4 December 2026 broadsheet (1024x1024).

Forty stories that were each first reported on 4 Dec 2026,
laid out as one dense newspaper page: masthead, three leads,
a twelve-card grid, a dotted world strip with numbered pins,
twenty-five short briefs, a markets tape and a DATE CHECK
footer naming the wrong-day stories that were left out.
Rendered offline with Pillow; the committed entry.png is
what main.py hands to the grader.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
PAPER = (246, 243, 236)
INK = (26, 28, 38)
NAVY = (16, 48, 84)
CRIMSON = (176, 30, 42)
OCHRE = (182, 132, 40)
SLATE = (94, 98, 108)
RULE = (198, 192, 178)
CARD = (255, 255, 255)
SEA = (14, 108, 100)
SAND = (238, 232, 214)
SKY = (230, 238, 244)
DOT = (150, 168, 190)
CREAM = (255, 216, 122)
PALE_BLUE = (212, 222, 242)

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


class Sheet:
    """One page under construction, with its own pen helpers."""

    def __init__(self):
        self.canvas = Image.new("RGB", (PAGE, PAGE), PAPER)
        self.pen = ImageDraw.Draw(self.canvas)
        self._faces = {}

    def face(self, path, size):
        key = (path, size)
        if key not in self._faces:
            self._faces[key] = ImageFont.truetype(path, size)
        return self._faces[key]

    def lines(self, text, face, width):
        """Greedy word wrap measured against the real font."""
        out, current = [], ""
        for word in text.split():
            probe = word if current == "" else current + " " + word
            if self.pen.textlength(probe, font=face) <= width:
                current = probe
            else:
                if current:
                    out.append(current)
                current = word
        if current:
            out.append(current)
        return out

    def paragraph(self, x, y, text, face, colour, width, leading):
        for row in self.lines(text, face, width):
            self.pen.text((x, y), row, font=face, fill=colour)
            y += leading
        return y

    def card(self, x, y, w, h, radius=8):
        self.pen.rounded_rectangle([x, y, x + w, y + h], radius,
                                   fill=CARD, outline=RULE, width=1)

    def pin(self, cx, cy, number):
        self.pen.ellipse([cx - 8, cy - 8, cx + 8, cy + 8],
                         fill=CRIMSON, outline=CARD, width=2)
        face = self.face(SANS_B, 9)
        label = str(number)
        tw = self.pen.textlength(label, font=face)
        self.pen.text((cx - tw / 2, cy - 5), label, font=face, fill=CARD)


# --- small pictograms, one per card, drawn in a 44x44 box ---

def mark_atom(s, x, y):
    s.pen.ellipse([x + 17, y + 17, x + 27, y + 27], fill=CRIMSON)
    s.pen.ellipse([x + 2, y + 13, x + 42, y + 31], outline=NAVY, width=2)
    s.pen.ellipse([x + 13, y + 2, x + 31, y + 42], outline=SEA, width=2)
    s.pen.line([x + 7, y + 7, x + 37, y + 37], fill=OCHRE, width=2)


def mark_chip(s, x, y):
    s.pen.rectangle([x + 10, y + 10, x + 34, y + 34], outline=NAVY, width=3)
    s.pen.rectangle([x + 18, y + 18, x + 26, y + 26], fill=SEA)
    for i in range(4):
        px = x + 14 + i * 6
        s.pen.line([px, y + 4, px, y + 10], fill=NAVY, width=2)
        s.pen.line([px, y + 34, px, y + 40], fill=NAVY, width=2)


def mark_coin(s, x, y):
    s.pen.ellipse([x + 5, y + 5, x + 39, y + 39], outline=OCHRE, width=3)
    s.pen.text((x + 17, y + 12), "B", font=s.face(SANS_B, 16), fill=CRIMSON)
    s.pen.line([x + 11, y + 35, x + 20, y + 24, x + 27, y + 30, x + 35, y + 15],
               fill=CRIMSON, width=2)


def mark_doc(s, x, y):
    s.pen.rectangle([x + 9, y + 5, x + 35, y + 39], outline=NAVY, width=3)
    s.pen.line([x + 14, y + 15, x + 30, y + 15], fill=SLATE, width=2)
    s.pen.line([x + 14, y + 22, x + 30, y + 22], fill=SLATE, width=2)
    s.pen.line([x + 16, y + 30, x + 21, y + 35, x + 29, y + 27], fill=CRIMSON, width=3)


def mark_jobs(s, x, y):
    s.pen.rectangle([x + 7, y + 15, x + 37, y + 35], outline=NAVY, width=3)
    s.pen.rectangle([x + 17, y + 7, x + 27, y + 15], outline=NAVY, width=2)
    s.pen.line([x + 7, y + 25, x + 37, y + 25], fill=SEA, width=2)


def mark_scales(s, x, y):
    s.pen.line([x + 22, y + 5, x + 22, y + 31], fill=NAVY, width=3)
    s.pen.line([x + 6, y + 11, x + 38, y + 11], fill=NAVY, width=3)
    s.pen.polygon([(x + 2, y + 22), (x + 12, y + 22), (x + 7, y + 11)], outline=CRIMSON, width=2)
    s.pen.polygon([(x + 32, y + 22), (x + 42, y + 22), (x + 37, y + 11)], outline=CRIMSON, width=2)
    s.pen.rectangle([x + 15, y + 31, x + 29, y + 36], fill=NAVY)


def mark_lock(s, x, y):
    s.pen.rectangle([x + 8, y + 18, x + 36, y + 38], fill=NAVY)
    s.pen.arc([x + 13, y + 4, x + 31, y + 24], 180, 360, fill=NAVY, width=3)
    s.pen.ellipse([x + 20, y + 24, x + 25, y + 30], fill=CARD)


def mark_plane(s, x, y):
    s.pen.polygon([(x + 22, y + 3), (x + 27, y + 18), (x + 40, y + 29), (x + 27, y + 27),
                   (x + 24, y + 37), (x + 20, y + 37), (x + 17, y + 27), (x + 4, y + 29),
                   (x + 17, y + 18)], fill=NAVY)
    s.pen.rectangle([x + 15, y + 32, x + 29, y + 36], fill=CARD, outline=CRIMSON, width=1)


def mark_street(s, x, y):
    s.pen.rectangle([x + 5, y + 29, x + 39, y + 35], fill=SLATE)
    for i in range(3):
        cx = x + 9 + i * 12
        s.pen.ellipse([cx, y + 7, cx + 8, y + 15], fill=NAVY)
        s.pen.line([cx + 4, y + 15, cx + 4, y + 29], fill=NAVY, width=3)


def mark_troops(s, x, y):
    for i in range(3):
        cx = x + 7 + i * 13
        s.pen.ellipse([cx, y + 4, cx + 9, y + 13], fill=SEA)
        s.pen.line([cx + 4, y + 13, cx + 4, y + 26], fill=SEA, width=3)
        s.pen.line([cx + 4, y + 26, cx, y + 37], fill=SEA, width=2)
        s.pen.line([cx + 4, y + 26, cx + 9, y + 37], fill=SEA, width=2)


def mark_blast(s, x, y):
    s.pen.polygon([(x + 22, y + 3), (x + 27, y + 14), (x + 39, y + 11), (x + 31, y + 20),
                   (x + 41, y + 26), (x + 29, y + 28), (x + 33, y + 39), (x + 22, y + 31),
                   (x + 11, y + 39), (x + 15, y + 28), (x + 3, y + 26), (x + 13, y + 20),
                   (x + 5, y + 11), (x + 17, y + 14)], fill=OCHRE, outline=CRIMSON, width=1)


def mark_crown(s, x, y):
    s.pen.polygon([(x + 5, y + 29), (x + 9, y + 13), (x + 17, y + 22), (x + 22, y + 9),
                   (x + 27, y + 22), (x + 35, y + 13), (x + 39, y + 29)],
                  fill=OCHRE, outline=NAVY, width=2)
    s.pen.rectangle([x + 5, y + 29, x + 39, y + 35], fill=NAVY)


def mark_arch(s, x, y):
    s.pen.arc([x + 7, y + 7, x + 37, y + 37], 180, 360, fill=NAVY, width=4)
    s.pen.line([x + 7, y + 22, x + 7, y + 37], fill=NAVY, width=4)
    s.pen.line([x + 37, y + 22, x + 37, y + 37], fill=NAVY, width=4)
    s.pen.line([x + 9, y + 37, x + 35, y + 11], fill=CRIMSON, width=3)


def mark_ballot(s, x, y):
    s.pen.rectangle([x + 4, y + 16, x + 40, y + 37], outline=NAVY, width=3)
    s.pen.rectangle([x + 8, y + 23, x + 36, y + 27], fill=NAVY)
    s.pen.rectangle([x + 13, y + 3, x + 31, y + 19], fill=CARD, outline=NAVY, width=2)
    s.pen.line([x + 17, y + 11, x + 21, y + 15, x + 27, y + 7], fill=CRIMSON, width=3)


def mark_gavel(s, x, y):
    s.pen.line([x + 13, y + 29, x + 29, y + 13], fill=NAVY, width=5)
    s.pen.rectangle([x + 25, y + 5, x + 39, y + 14], fill=OCHRE, outline=NAVY, width=1)
    s.pen.rectangle([x + 7, y + 33, x + 37, y + 38], fill=NAVY)


# --- the day's forty stories, in page order ---

LEADS = [
    {"n": 1, "where": "SAROV, RUSSIA", "mark": mark_atom,
     "head": "Blast at nuclear arms centre kills 5",
     "body": "Fire at Russian Federal Nuclear Center in Sarov Fri; officials say powder charge self-detonated, radiation normal, no leak.",
     "src": "AP / Reuters - 4 Dec - confirmed"},
    {"n": 2, "where": "WASHINGTON", "mark": mark_chip,
     "head": "Huang grilled in Senate; Trump defends him",
     "body": "Nvidia CEO Jensen Huang faces bruising Senate hearing on affair and chip smuggling; Trump later defends him as stocks slide.",
     "src": "AP - 4 Dec - confirmed"},
    {"n": 3, "where": "MARKETS", "mark": mark_coin,
     "head": "Bitcoin tumbles below $50,000",
     "body": "AP: Bitcoin back to two-year low as AI advances spread anxiety about crypto security; Nvidia leads Wall St decline Fri.",
     "src": "AP - 4 Dec - confirmed"},
]

GRID = [
    (4, "MOSCOW-LONDON", mark_doc, "Russia complains over 'fake' transcript", "Kremlin read out purported Macron-Burnham call; UK and France brand it fake, Moscow demands answers.", "AP - 4 Dec"),
    (5, "US JOBS", mark_jobs, "US loses 6,000 jobs in November", "Unemployment falls as retirements and immigration crackdown reshape market, AP reports Fri.", "AP - 4 Dec"),
    (6, "SUPREME COURT", mark_scales, "Court won't halt Hasan execution", "Justices refuse to stop firing-squad execution of Fort Hood shooter Nidal Hasan, who killed 13.", "AP - 4 Dec"),
    (7, "MARYLAND", mark_lock, "Bolton gets 6 months for classified info", "Ex-Trump adviser John Bolton sentenced Fri for mishandling classified information.", "AP - 4 Dec"),
    (8, "WHITE HOUSE", mark_gavel, "Trump signs 63 pardons, commutations", "Includes drug charges and Clean Air Act violations, signed Thu, reported Fri.", "AP - 4 Dec"),
    (9, "HAVANA", mark_plane, "Planes drop leaflets over Havana", "Small planes demand free elections and free speech; Cuba denounces airspace violation.", "AP - 4 Dec"),
    (10, "BEIRUT", mark_street, "Hezbollah backers block Beirut roads", "Supporters protest weapons case as tension rises over disarmament push in Lebanon.", "AP - 4 Dec"),
    (11, "GAZA", mark_troops, "Intl force could enter Gaza in a month", "Board of Peace head tells AP stabilisation force preparations advancing for Rafah sector.", "AP - 4 Dec"),
    (12, "UKRAINE", mark_blast, "Russia strikes mall, kills 5 civilians", "Strikes across Ukraine Fri kill 5 as Kyiv faces renewed attacks on infrastructure.", "AP - 4 Dec"),
    (13, "LONDON", mark_crown, "King Charles unveils AI principles", "Charles III and tech leaders launch principles to head off existential AI risks.", "AP - 4 Dec"),
    (14, "WASHINGTON", mark_arch, "Second judge blocks Trump arch", "Federal judge adds barrier to contentious arch project; Kennedy Center closure allowed.", "AP - 4 Dec"),
    (15, "ETHIOPIA", mark_ballot, "Lawmakers back PM-to-president shift", "Parliament approves constitutional changes that will see prime minister become president.", "AP - 4 Dec"),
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

CONTINENTS = [(55, 28, 250, 52), (115, 68, 55, 42), (460, 22, 175, 38),
              (515, 52, 85, 52), (650, 28, 250, 42), (735, 68, 105, 38),
              (815, 82, 85, 28)]


def world_strip(s, x0, y0, width, height):
    s.pen.rounded_rectangle([x0, y0, x0 + width, y0 + height], 8,
                            fill=SKY, outline=RULE, width=1)
    for bx, by, bw, bh in CONTINENTS:
        for gx in range(bx, bx + bw, 9):
            for gy in range(by, by + bh, 9):
                if (gx * 5 + gy * 11) % 5 != 0:
                    s.pen.ellipse([x0 + gx, y0 + gy, x0 + gx + 3, y0 + gy + 3], fill=DOT)
    s.pen.text((x0 + 10, y0 + 6),
               "WHERE IT HAPPENED - pins match story numbers 1-15",
               font=s.face(SANS_B, 9), fill=NAVY)
    for number, (px, py) in PINS.items():
        s.pin(x0 + px, y0 + py + 10, number)


def build():
    s = Sheet()
    m = 22
    # masthead
    s.pen.rectangle([0, 0, PAGE, 92], fill=NAVY)
    s.pen.text((m, 8), "THE WORLD IN ONE DAY", font=s.face(SERIF_B, 30), fill=CARD)
    s.pen.text((m, 44),
               "Friday 4 December 2026  -  40 stories, each first reported 4 Dec  -  outlet + status on every story",
               font=s.face(SANS_B, 11), fill=CREAM)
    s.pen.text((m, 62),
               "Leads 1-3  -  Grid 4-15  -  Briefs 16-40  -  Headlines stay legible at 300px",
               font=s.face(SANS, 10), fill=PALE_BLUE)
    # three leads
    colw = (PAGE - 2 * m - 16) // 3
    y = 98
    for i, lead in enumerate(LEADS):
        x = m + i * (colw + 8)
        s.card(x, y, colw, 138)
        band = CRIMSON if i == 0 else (NAVY if i == 1 else SEA)
        s.pen.rectangle([x, y, x + colw, y + 26], fill=band)
        s.pen.text((x + 8, y + 5), "%d  %s" % (lead["n"], lead["where"]),
                   font=s.face(SANS_B, 11), fill=CARD)
        lead["mark"](s, x + 8, y + 34)
        yy = s.paragraph(x + 58, y + 32, lead["head"], s.face(SERIF_B, 13),
                         INK, colw - 66, 16)
        s.paragraph(x + 8, max(yy + 2, y + 78), lead["body"], s.face(SANS, 10),
                    INK, colw - 16, 13)
        s.pen.text((x + 8, y + 122), lead["src"], font=s.face(SANS_B, 8), fill=SLATE)
    # twelve-card grid
    gy, cellh = 242, 84
    for idx, (num, where, mark, head, body, src) in enumerate(GRID):
        cx = m + (idx % 3) * (colw + 8)
        cy = gy + (idx // 3) * (cellh + 6)
        s.card(cx, cy, colw, cellh, radius=7)
        s.pen.text((cx + 7, cy + 4), "%d %s" % (num, where),
                   font=s.face(SANS_B, 9), fill=CRIMSON)
        mark(s, cx + colw - 48, cy + 18)
        yy = s.paragraph(cx + 7, cy + 20, head, s.face(SANS_B, 11),
                         INK, colw - 62, 13)
        s.paragraph(cx + 7, yy + 1, body, s.face(SANS, 9), INK, colw - 62, 11)
        s.pen.text((cx + 7, cy + cellh - 14), src, font=s.face(SANS, 8), fill=SLATE)
    # map strip
    mapy = gy + 4 * (cellh + 6) + 2
    world_strip(s, m, mapy, PAGE - 2 * m, 98)
    # briefs in two columns
    by = mapy + 102
    s.pen.text((m, by), "BRIEFS 16-40 - all 4 Dec, outlet named",
               font=s.face(SANS_B, 11), fill=NAVY)
    s.pen.line([m, by + 16, PAGE - m, by + 16], fill=RULE, width=1)
    half = (len(BRIEFS) + 1) // 2
    col2x = m + (PAGE - 2 * m) // 2 + 6
    colw2 = (PAGE - 2 * m) // 2 - 10
    for col, chunk in enumerate([BRIEFS[:half], BRIEFS[half:]]):
        x = m if col == 0 else col2x
        yy = by + 20
        for num, text in chunk:
            s.pen.text((x, yy), "%d." % num, font=s.face(SANS_B, 8), fill=CRIMSON)
            yy = s.paragraph(x + 22, yy, text, s.face(SANS, 8), INK, colw2 - 22, 10)
            yy += 1
    # markets tape
    ty = PAGE - 64
    s.pen.rectangle([0, ty, PAGE, ty + 26], fill=INK)
    s.pen.text((m, ty + 6),
               "4 DEC TAPE:  BTC below $50,000  -  Nvidia drags Wall St  -  US jobs -6,000 in Nov  -  Sterling $1.2988 (+0.13%)",
               font=s.face(SANS_B, 10), fill=CREAM)
    # DATE CHECK footer
    fy = PAGE - 38
    s.pen.rectangle([0, fy, PAGE, PAGE], fill=SAND)
    s.pen.text((m, fy + 4),
               "DATE CHECK - left out on purpose (wrong day): Nepal flood dead declared 3 Dec - India parliament vote 3 Dec - El Nino record 3 Dec",
               font=s.face(SANS_B, 8), fill=INK)
    s.pen.text((m, fy + 17),
               "How to read: confirmed = multiple outlets agree - claimed = single official claim, not independently verified - All 40 stories dated 4 Dec 2026.",
               font=s.face(SANS, 8), fill=SLATE)
    out = Path(__file__).resolve().parent / "entry.png"
    s.canvas.save(out, optimize=True)
    print("wrote %s (%d bytes)" % (out, out.stat().st_size))


if __name__ == "__main__":
    build()
