#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024 PNG).
Original work drawn with PIL. Deterministic: no timestamps, no randomness.
Run: python3 gen_image.py  -> writes entry.png next to this script (repo dir)."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 34                      # margin
CW = W - 2 * M              # 956 content width
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (90, 90, 90)
RULE = (18, 18, 18)

FD = "/usr/share/fonts/truetype/dejavu/"

def font(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SERIF_I = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), (255, 253, 248))
d = ImageDraw.Draw(img)

def wrap(text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(text, f, x, y, max_w, leading, color=INK):
    for ln in wrap(text, f, max_w):
        d.text((x, y), ln, font=f, fill=color)
        y += leading
    return y

def headline(text, f, x, y, max_w, leading):
    return para(text, f, x, y, max_w, leading)

def rule(y, w=4, color=RULE):
    d.rectangle([M, y, W - M, y + w - 1], fill=color)
    return y + w

def kicker(text, x, y, size=20):
    d.text((x, y), text, font=SANS_B(size), fill=RED)
    return y + size + 6

y = 12
# --- top dateline bar ---
d.text((M, y), "FRIDAY, 4 DECEMBER 2026", font=SANS_B(20), fill=INK)
r = "ONE DAY  •  THE WHOLE WORLD"
d.text((W - M - d.textlength(r, font=SANS_B(20)), y), r, font=SANS_B(20), fill=INK)
y += 30
y = rule(y, 2)
y += 6
# --- masthead ---
mast = "THE WORLD"
mw = d.textlength(mast, font=SERIF_B(76))
d.text(((W - mw) / 2, y), mast, font=SERIF_B(76), fill=INK)
y += 88
strap = "The front page of Friday, 4 December 2026  —  12 stories from six continents"
sw = d.textlength(strap, font=SERIF_I(19))
d.text(((W - sw) / 2, y), strap, font=SERIF_I(19), fill=GREY)
y += 24
y = rule(y, 5)
y += 12

# --- LEAD STORY: RBI rate hike (full width, with drawn chart panel on right) ---
lead_x, lead_w = M, 640
y0 = y
y = kicker("INDIA  •  ECONOMY", lead_x, y, 21)
y = headline("India's central bank shocks with 50-point rate rise", SERIF_B(38), lead_x, y, lead_w, 44)
y = para("The Reserve Bank lifts its repo rate to 6.00% on Friday, double the "
         "rise markets expected, as October inflation hits 6.1%.", SANS(20), lead_x, y, lead_w, 26)
y = para("Growth stays strong: GDP rose 7.9% in July-September. Loan costs will rise for borrowers.",
         SANS(17), lead_x, y + 4, lead_w, 23, color=GREY)
lead_bottom = y
# drawn chart panel (right): rising bars 5.50 -> 6.00
px, py, pw, ph = M + 668, y0, CW - 668, lead_bottom - y0
d.rectangle([px, py, px + pw, py + ph], outline=INK, width=2)
base = py + ph - 58
d.rectangle([px + 12, base, px + pw - 12, base + 2], fill=INK)
bars = [("5.50%", 34, GREY), ("5.75%", 58, GREY), ("6.00%", 84, RED)]
bx = px + 26
for label, hgt, col in bars:
    d.rectangle([bx, base - hgt, bx + 56, base], fill=col)
    lw = d.textlength(label, font=SANS_B(14))
    d.text((bx + 28 - lw / 2, base - hgt - 20), label, font=SANS_B(14), fill=INK)
    bx += 76
cap = "Repo rate, India: 5.50% to 6.00% on Friday. Drawing."
cap_y = para(cap, SANS(14), px + 12, py + ph - 36, pw - 24, 16, color=GREY)
y = max(lead_bottom, py + ph) + 6
y = rule(y, 2)
y += 10

# --- two-column stories: NVIDIA / G20 ---
def story(x, w, kick, head, lead, head_size=24, lead_size=16):
    yy = kicker(kick, x, y, 19)
    yy = headline(head, SERIF_B(head_size), x, yy, w, head_size + 5)
    yy = para(lead, SANS(lead_size), x, yy, w, lead_size + 4)
    return yy

col_w = (CW - 24) // 2
y1 = story(M, col_w, "UNITED STATES  •  TECHNOLOGY",
           "Huang admits Nvidia chips were smuggled to China",
           "The Nvidia chief tells a Senate hearing on Thursday that computers with its chips are being smuggled to China. (BBC)")
y2 = story(M + col_w + 24, col_w, "RUSSIA  •  UNITED STATES",
           "Trump: Putin unlikely to attend the G20",
           "Trump says on Friday he does not think Putin will attend the 14-15 December summit; Lavrov will lead Russia's delegation. (Reuters)")
y = max(y1, y2) + 6
y = rule(y, 1)
y += 10

# --- 2x2 grid: LEBANON / LAGARDE / ODISHA / SYRIA ---
def grid_story(x, w, kick, head, lead):
    yy = kicker(kick, x, y, 17)
    yy = headline(head, SERIF_B(23), x, yy, w, 28)
    yy = para(lead, SANS(15), x, yy, w, 20)
    return yy

y1 = grid_story(M, col_w, "LEBANON  •  PROTESTS",
                "Hezbollah calls a 'day of rage' across Lebanon",
                "Protesters gather on Friday against a cabinet decision on the group's weapons transfers.")
y2 = grid_story(M + col_w + 24, col_w, "DAVOS  •  ECONOMY",
                "Lagarde elected next World Economic Forum chair",
                "The WEF board elects the outgoing ECB president on Friday to succeed Klaus Schwab.")
y = max(y1, y2) + 8
y1 = grid_story(M, col_w, "INDIA  •  DISASTER",
                "At least 25 dead in Odisha hooch tragedy",
                "Officials confirm 25 deaths from spurious liquor in Balasore; eight are arrested and an inquiry is ordered.")
y2 = grid_story(M + col_w + 24, col_w, "MIDDLE EAST  •  SYRIA",
                "Israel strikes armed suspects in southern Syria",
                "The Israeli military says on Friday it struck six armed suspects identified near the border.")
y = max(y1, y2) + 6
y = rule(y, 2)
y += 8

# --- ALSO TODAY strip ---
d.rectangle([M, y, W - M, y + 30], fill=INK)
d.text((M + 12, y + 4), "ALSO TODAY  —  4 DECEMBER 2026", font=SANS_B(20), fill=(255, 253, 248))
y += 34
also = [
    ("EUROPE", "EU imposes anti-subsidy duties on China tyres and paper, up to 24%."),
    ("UNITED STATES", "Trump signs 63 pardons and commutations on Thursday, drug and Clean Air Act cases."),
    ("FRANCE", "Prosecutor drops the Villepin case over Napoleon sculptures."),
    ("MARKETS", "Bitcoin sinks toward $50,000; $51,140 on Friday, down 3.1%."),
    ("MIGRATION", "UN agency extends aid for US deportees now in Cameroon."),
]
for tag, txt in also:
    d.text((M, y), tag + "  —  ", font=SANS_B(17), fill=RED)
    tw = d.textlength(tag + "  —  ", font=SANS_B(18))
    y = para(txt, SANS(17), M + tw, y, CW - tw, 21)
    y += 1
y += 4
y = rule(y, 1)
y += 6
foot = "Sources: Reuters, AP, BBC, Xinhua, Le Monde — 4 Dec 2026. Drawings only."
y = para(foot, SANS(14), M, y, CW, 18, color=GREY)

print("DEBUG y after footer:", y)
assert y <= H - 8, f"overflow: content ends at y={y}"
img.save("entry.png", optimize=True)
print(f"saved entry.png, content ends y={y}")
