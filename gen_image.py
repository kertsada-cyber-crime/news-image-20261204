#!/usr/bin/env python3
"""Draw the front page for Friday 4 December 2026 (1024x1024 PNG).

This is an original newspaper front page, "THE WORLD", drawn with PIL:
12 verified world-news stories from six continents, laid out like a
printed paper — dateline bar, masthead, lead story with a drawn chart,
two-column stories, a 2x2 grid, and an "Also today" strip.

Deterministic on purpose: no timestamps, no randomness, no network.
Run it from this directory and it writes ``entry.png`` next to itself:

    python3 gen_image.py
"""

import textwrap
from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- page setup
PAGE_W, PAGE_H = 1024, 1024
MARGIN = 34
CONTENT_W = PAGE_W - 2 * MARGIN  # 956

PAPER = (255, 253, 248)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (90, 90, 90)

DEJAVU = "/usr/share/fonts/truetype/dejavu/"
NOTO_ITALIC = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"


def load_font(filename, size):
    return ImageFont.truetype(DEJAVU + filename, size)


def serif_bold(size):
    return load_font("DejaVuSerif-Bold.ttf", size)


def serif(size):
    return load_font("DejaVuSerif.ttf", size)


def serif_italic(size):
    return ImageFont.truetype(NOTO_ITALIC, size)


def sans_bold(size):
    return load_font("DejaVuSans-Bold.ttf", size)


def sans(size):
    return load_font("DejaVuSans.ttf", size)


canvas = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
pen = ImageDraw.Draw(canvas)


# ---------------------------------------------------------------- text helpers
def wrap_lines(text, fnt, max_w):
    """Greedy word wrap: keep adding words while the line still fits."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if pen.textlength(trial, font=fnt) <= max_w:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_paragraph(text, fnt, x, y, max_w, leading, color=INK):
    """Draw wrapped text starting at (x, y); return the y below it."""
    for line in wrap_lines(text, fnt, max_w):
        pen.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def draw_headline(text, fnt, x, y, max_w, leading):
    return draw_paragraph(text, fnt, x, y, max_w, leading)


def draw_rule(y, thickness=4, color=INK):
    pen.rectangle([MARGIN, y, PAGE_W - MARGIN, y + thickness - 1], fill=color)
    return y + thickness


def draw_kicker(text, x, y, size=20):
    pen.text((x, y), text, font=sans_bold(size), fill=RED)
    return y + size + 6


# ---------------------------------------------------------------- top of page
cursor = 12
# dateline bar
pen.text((MARGIN, cursor), "FRIDAY, 4 DECEMBER 2026", font=sans_bold(20), fill=INK)
tagline = "ONE DAY  •  THE WHOLE WORLD"
pen.text(
    (PAGE_W - MARGIN - pen.textlength(tagline, font=sans_bold(20)), cursor),
    tagline,
    font=sans_bold(20),
    fill=INK,
)
cursor += 30
cursor = draw_rule(cursor, 2)
cursor += 6

# masthead
masthead = "THE WORLD"
mast_w = pen.textlength(masthead, font=serif_bold(76))
pen.text(((PAGE_W - mast_w) / 2, cursor), masthead, font=serif_bold(76), fill=INK)
cursor += 88
strap = "The front page of Friday, 4 December 2026  —  12 stories from six continents"
strap_w = pen.textlength(strap, font=serif_italic(19))
pen.text(((PAGE_W - strap_w) / 2, cursor), strap, font=serif_italic(19), fill=GREY)
cursor += 24
cursor = draw_rule(cursor, 5)
cursor += 12

# ---------------------------------------------------------------- lead story
# RBI rate hike, full width, with a drawn chart panel on the right.
lead_x, lead_w = MARGIN, 640
lead_top = cursor
cursor = draw_kicker("INDIA  •  ECONOMY", lead_x, cursor, 21)
cursor = draw_headline(
    "India's central bank shocks with 50-point rate rise",
    serif_bold(38),
    lead_x,
    cursor,
    lead_w,
    44,
)
cursor = draw_paragraph(
    "The Reserve Bank lifts its repo rate to 6.00% on Friday, double the "
    "rise markets expected, as October inflation hits 6.1%.",
    sans(20),
    lead_x,
    cursor,
    lead_w,
    26,
)
cursor = draw_paragraph(
    "Growth stays strong: GDP rose 7.9% in July-September. Loan costs will rise for borrowers.",
    sans(17),
    lead_x,
    cursor + 4,
    lead_w,
    23,
    color=GREY,
)
lead_bottom = cursor

# drawn chart panel: rising bars 5.50 -> 6.00
panel_x, panel_y = MARGIN + 668, lead_top
panel_w, panel_h = CONTENT_W - 668, lead_bottom - lead_top
pen.rectangle(
    [panel_x, panel_y, panel_x + panel_w, panel_y + panel_h],
    outline=INK,
    width=2,
)
chart_base = panel_y + panel_h - 58
pen.rectangle(
    [panel_x + 12, chart_base, panel_x + panel_w - 12, chart_base + 2],
    fill=INK,
)
bars = [("5.50%", 34, GREY), ("5.75%", 58, GREY), ("6.00%", 84, RED)]
bar_x = panel_x + 26
for label, height, colour in bars:
    pen.rectangle([bar_x, chart_base - height, bar_x + 56, chart_base], fill=colour)
    label_w = pen.textlength(label, font=sans_bold(14))
    pen.text(
        (bar_x + 28 - label_w / 2, chart_base - height - 20),
        label,
        font=sans_bold(14),
        fill=INK,
    )
    bar_x += 76
caption = "Repo rate, India: 5.50% to 6.00% on Friday. Drawing."
draw_paragraph(
    caption, sans(14), panel_x + 12, panel_y + panel_h - 36, panel_w - 24, 16, color=GREY
)
cursor = max(lead_bottom, panel_y + panel_h) + 6
cursor = draw_rule(cursor, 2)
cursor += 10

# ---------------------------------------------------------------- two columns
def two_column_story(x, w, kick, head, lead, head_size=24, lead_size=16):
    yy = draw_kicker(kick, x, cursor, 19)
    yy = draw_headline(head, serif_bold(head_size), x, yy, w, head_size + 5)
    yy = draw_paragraph(lead, sans(lead_size), x, yy, w, lead_size + 4)
    return yy


half_w = (CONTENT_W - 24) // 2
left_end = two_column_story(
    MARGIN,
    half_w,
    "UNITED STATES  •  TECHNOLOGY",
    "Huang admits Nvidia chips were smuggled to China",
    "The Nvidia chief tells a Senate hearing on Thursday that computers with its chips are being smuggled to China. (BBC)",
)
right_end = two_column_story(
    MARGIN + half_w + 24,
    half_w,
    "RUSSIA  •  UNITED STATES",
    "Trump: Putin unlikely to attend the G20",
    "Trump says on Friday he does not think Putin will attend the 14-15 December summit; Lavrov will lead Russia's delegation. (Reuters)",
)
cursor = max(left_end, right_end) + 6
cursor = draw_rule(cursor, 1)
cursor += 10

# ---------------------------------------------------------------- 2x2 grid
def grid_story(x, w, kick, head, lead):
    yy = draw_kicker(kick, x, cursor, 17)
    yy = draw_headline(head, serif_bold(23), x, yy, w, 28)
    yy = draw_paragraph(lead, sans(15), x, yy, w, 20)
    return yy


left_end = grid_story(
    MARGIN,
    half_w,
    "LEBANON  •  PROTESTS",
    "Hezbollah calls a 'day of rage' across Lebanon",
    "Protesters gather on Friday against a cabinet decision on the group's weapons transfers.",
)
right_end = grid_story(
    MARGIN + half_w + 24,
    half_w,
    "DAVOS  •  ECONOMY",
    "Lagarde elected next World Economic Forum chair",
    "The WEF board elects the outgoing ECB president on Friday to succeed Klaus Schwab.",
)
cursor = max(left_end, right_end) + 8
left_end = grid_story(
    MARGIN,
    half_w,
    "INDIA  •  DISASTER",
    "At least 25 dead in Odisha hooch tragedy",
    "Officials confirm 25 deaths from spurious liquor in Balasore; eight are arrested and an inquiry is ordered.",
)
right_end = grid_story(
    MARGIN + half_w + 24,
    half_w,
    "MIDDLE EAST  •  SYRIA",
    "Israel strikes armed suspects in southern Syria",
    "The Israeli military says on Friday it struck six armed suspects identified near the border.",
)
cursor = max(left_end, right_end) + 6
cursor = draw_rule(cursor, 2)
cursor += 8

# ---------------------------------------------------------------- also today
pen.rectangle([MARGIN, cursor, PAGE_W - MARGIN, cursor + 30], fill=INK)
pen.text(
    (MARGIN + 12, cursor + 4),
    "ALSO TODAY  —  4 DECEMBER 2026",
    font=sans_bold(20),
    fill=PAPER,
)
cursor += 34
also_today = [
    ("EUROPE", "EU imposes anti-subsidy duties on China tyres and paper, up to 24%."),
    ("UNITED STATES", "Trump signs 63 pardons and commutations on Thursday, drug and Clean Air Act cases."),
    ("FRANCE", "Prosecutor drops the Villepin case over Napoleon sculptures."),
    ("MARKETS", "Bitcoin sinks toward $50,000; $51,140 on Friday, down 3.1%."),
    ("MIGRATION", "UN agency extends aid for US deportees now in Cameroon."),
]
for tag, text in also_today:
    pen.text((MARGIN, cursor), tag + "  —  ", font=sans_bold(17), fill=RED)
    # NOTE: the tag gap is measured at 18pt on purpose, even though the
    # tag itself is drawn at 17pt — that is the spacing the layout was
    # built around, so keep the two sizes as they are.
    tag_w = pen.textlength(tag + "  —  ", font=sans_bold(18))
    cursor = draw_paragraph(text, sans(17), MARGIN + tag_w, cursor, CONTENT_W - tag_w, 21)
    cursor += 1
cursor += 4
cursor = draw_rule(cursor, 1)
cursor += 6
footer = "Sources: Reuters, AP, BBC, Xinhua, Le Monde — 4 Dec 2026. Drawings only."
cursor = draw_paragraph(footer, sans(14), MARGIN, cursor, CONTENT_W, 18, color=GREY)

print("DEBUG y after footer:", cursor)
assert cursor <= PAGE_H - 8, f"overflow: content ends at y={cursor}"
canvas.save("entry.png", optimize=True)
print(f"saved entry.png, content ends y={cursor}")
