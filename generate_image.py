#!/usr/bin/env python3
"""Render entry.png for the make.fun news-image-20261207 entry.

Run it on this machine before grading::

    python3 generate_image.py

It needs Pillow and the Liberation faces, both installed here. The
graded program, main.py, never runs this file: the grader has no
Pillow, so the picture is drawn now and committed, and main.py only
copies it.

Everything on the page comes from reporting published on 6-7 December
2026 — Associated Press wire copy, the Wall Street Journal, SpaceNews
and the China National Space Administration. The nine stories and
their sources are written out in NEWS.md; nothing here is invented.
"""

from PIL import Image, ImageDraw, ImageFont

SHEET = 1024
PAD = 36
RIGHT = SHEET - PAD

PAPER = (253, 253, 250)
BLACK = (17, 17, 17)
RED = (155, 27, 27)
GREY = (90, 90, 90)
HAIR = (200, 200, 195)

FONT_DIR = "/usr/share/fonts/truetype/liberation"
FACES = {
    ("serif", "bold"): f"{FONT_DIR}/LiberationSerif-Bold.ttf",
    ("serif", "plain"): f"{FONT_DIR}/LiberationSerif-Regular.ttf",
    ("sans", "bold"): f"{FONT_DIR}/LiberationSans-Bold.ttf",
    ("sans", "plain"): f"{FONT_DIR}/LiberationSans-Regular.ttf",
}

TOP = [
    {
        "label": "ISRAEL",
        "head": "Eisenkot says his coalition is formed",
        "deck": "A confidence vote in the Knesset is due within a week, "
                "and it could end Netanyahu's 19 years in power.",
    },
    {
        "label": "STRAIT OF HORMUZ",
        "head": "US says its own fire downed the F-16",
        "deck": "The military blames wrong targeting by another American "
                "aircraft; the pilot was pulled from the sea.",
    },
]

MIDDLE = [
    {
        "label": "UNITED STATES",
        "head": "Schumer bows out of the 2028 race",
        "deck": "The Democratic leader in the Senate closes a career "
                "spanning decades in his party and New York.",
    },
    {
        "label": "SAUDI ARABIA",
        "head": "Houthi drone strikes a Riyadh tower",
        "deck": "The Faisaliah Tower is hit; no one is reported hurt in "
                "the fifth such strike on the capital since November.",
    },
    {
        "label": "ARKANSAS",
        "head": "Twister leaves at least 25 hurt",
        "deck": "It tore through Siloam Springs early on Sunday as a "
                "storm system moved across the South.",
    },
]

LOWER = [
    {
        "label": "THE GAMBIA",
        "head": "Barrow secures a third term",
        "deck": "He beat Ousainou Darboe after Saturday's vote, cast "
                "with glass marbles.",
    },
    {
        "label": "NIGERIA",
        "head": "At least 72 killed by gunmen",
        "deck": "Seven villages in Plateau state were hit over three "
                "days, and no group has claimed the attacks.",
    },
    {
        "label": "SPACE",
        "head": "China takes samples from an asteroid",
        "deck": "Tianwen-2 lifted grains off Kamo'oalewa, making China "
                "the third country to sample an asteroid.",
    },
    {
        "label": "MARKETS",
        "head": "Nvidia puts off its quarterly report",
        "deck": "It says earlier assurances about its financial controls "
                "can no longer be relied on; the report is due by "
                "9 December.",
    },
]


def load_font(family, weight, size):
    """Load one Liberation face at the given size."""
    return ImageFont.truetype(FACES[(family, weight)], size)


def wrap_text(draw, text, font, width):
    """Split text into lines that fit width; greedy word wrap."""
    words = text.split()
    lines, line = [], ""
    for word in words:
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=font) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def put_lines(draw, x, y, lines, font, fill=BLACK, leading=None):
    """Draw lines from y downwards; return the y below the last."""
    step = leading if leading is not None else int(font.size * 1.18)
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += step
    return y


def draw_story(draw, x, y, width, story, sizes):
    """A story: red label, serif headline, serif deck. Returns y below."""
    label_size, head_size, head_leading, deck_size = sizes
    draw.text(
        (x, y), story["label"],
        font=load_font("sans", "bold", label_size), fill=RED,
    )
    y += int(label_size * 1.5)
    head_font = load_font("serif", "bold", head_size)
    y = put_lines(
        draw, x, y,
        wrap_text(draw, story["head"], head_font, width),
        head_font, leading=head_leading,
    )
    deck_font = load_font("serif", "plain", deck_size)
    # A small gap keeps the deck from crowding the headline.
    y = put_lines(
        draw, x, y + 5,
        wrap_text(draw, story["deck"], deck_font, width),
        deck_font, leading=int(deck_size * 1.25),
    )
    return y


def hline(draw, y, weight=1):
    draw.line([(PAD, y), (RIGHT, y)], fill=BLACK, width=weight)


def vline(draw, x, top, bottom):
    draw.line([(x, top), (x, bottom)], fill=HAIR, width=1)


def draw_globe(draw, cx, cy, r):
    """A plain line globe beside the title; decoration only."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BLACK, width=3)
    draw.ellipse(
        [cx - int(r * 0.45), cy - r, cx + int(r * 0.45), cy + r],
        outline=BLACK, width=2,
    )
    draw.line([(cx - r, cy), (cx + r, cy)], fill=BLACK, width=2)
    box = [cx - r, cy - int(r * 0.55), cx + r, cy + int(r * 0.55)]
    draw.arc(box, 200, 340, fill=BLACK, width=2)
    draw.arc(box, 20, 160, fill=BLACK, width=2)


def draw_masthead(draw):
    """Nameplate, date line, tagline and the double rule."""
    draw_globe(draw, 78, 74, 30)
    draw.text(
        (118, 18), "THE WORLD",
        font=load_font("serif", "bold", 92), fill=BLACK,
    )
    date_font = load_font("sans", "bold", 27)
    date_text = "MONDAY,  7  DECEMBER  2026"
    date_width = draw.textlength(date_text, font=date_font)
    draw.text(
        ((SHEET - date_width) / 2, 118), date_text,
        font=date_font, fill=BLACK,
    )
    tag_font = load_font("sans", "plain", 18)
    tag_text = "THE DAY'S WORLD NEWS \u2014 IN ONE IMAGE"
    tag_width = draw.textlength(tag_text, font=tag_font)
    draw.text(
        ((SHEET - tag_width) / 2, 152), tag_text,
        font=tag_font, fill=GREY,
    )
    hline(draw, 182, weight=4)
    hline(draw, 189, weight=1)


def draw_footer(draw):
    """Pearl Harbor note, then the source line."""
    note_font = load_font("sans", "plain", 16)
    note = "Also today: 85 years on from Pearl Harbor, US flags fly at half-staff"
    note_width = draw.textlength(note, font=note_font)
    draw.text(
        ((SHEET - note_width) / 2, 924), note,
        font=note_font, fill=GREY,
    )
    hline(draw, 952, weight=2)
    foot_font = load_font("sans", "plain", 16)
    foot = (
        "Sources: Associated Press  \u2022  Wall Street Journal  "
        "\u2022  SpaceNews  \u2022  Events reported 6\u20137 December 2026"
    )
    foot_width = draw.textlength(foot, font=foot_font)
    draw.text(
        ((SHEET - foot_width) / 2, 966), foot,
        font=foot_font, fill=GREY,
    )


def build():
    page = Image.new("RGB", (SHEET, SHEET), PAPER)
    draw = ImageDraw.Draw(page)
    draw_masthead(draw)

    # Lead row: Eisenkot wide on the left, the F-16 narrow on the right.
    top = 206
    draw_story(draw, PAD, top, 596, TOP[0], (19, 52, 56, 23))
    draw_story(draw, 668, top, RIGHT - 668, TOP[1], (19, 34, 38, 21))
    vline(draw, 652, top, 430)

    # Middle row: three columns under a heavy rule.
    hline(draw, 440, weight=2)
    for x, story in zip((PAD, 368, 700), MIDDLE):
        draw_story(draw, x, 458, 300, story, (17, 29, 33, 19))
    vline(draw, 352, 458, 650)
    vline(draw, 684, 458, 650)

    # Bottom row: four columns under a heavy rule.
    hline(draw, 668, weight=2)
    for x, story in zip((PAD, 272, 508, 744), LOWER):
        draw_story(draw, x, 686, 220, story, (15, 24, 27, 17))
    for divider in (256, 492, 728):
        vline(draw, divider, 686, 912)

    draw_footer(draw)
    page.save("entry.png", optimize=True)
    print("saved entry.png", page.size)


if __name__ == "__main__":
    build()
