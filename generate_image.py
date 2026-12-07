#!/usr/bin/env python3
"""Draw entry.png for the make.fun news-image-20261207 entry (build time).

Needs Pillow and the Liberation fonts; both are on this machine::

    python3 generate_image.py

The graded program, main.py, never imports Pillow -- the grader runs
standard-library Python only, so the picture has to be rendered here
and committed. main.py only copies the finished file.

Every fact drawn here comes from reporting published on 6-7 December
2026 (Associated Press wire, the Wall Street Journal, SpaceNews, the
China National Space Administration; the full sourcing is in NEWS.md).
Nothing is invented: the Eisenkot coalition, the F-16 friendly-fire
finding, Schumer's 2028 decision, the Riyadh tower strike, 25 injured
in the Arkansas tornado, Barrow's third term, 72 killed in Plateau
state, the Tianwen-2 sampling and Nvidia's late 10-Q are all as
reported that day.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 36
EDGE = PAGE - MARGIN

BG = (253, 253, 250)
INK = (17, 17, 17)
ACCENT = (155, 27, 27)
MUTED = (90, 90, 90)
FAINT = (200, 200, 195)

FACE_PATHS = {
    ("serif", "bold"): "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    ("serif", "plain"): "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    ("sans", "bold"): "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ("sans", "plain"): "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
}

# Each story: section label, headline, one-sentence deck.
LEAD_STORIES = [
    {
        "label": "ISRAEL",
        "head": "Eisenkot forms a government",
        "deck": "A Knesset vote within a week could end 19 years of "
                "Netanyahu rule.",
    },
    {
        "label": "STRAIT OF HORMUZ",
        "head": "F-16 downed by friendly fire, US says",
        "deck": "The military blames \u201cincorrect targeting\u201d by "
                "another US aircraft; the pilot was rescued from the sea.",
    },
]

MID_STORIES = [
    {
        "label": "UNITED STATES",
        "head": "Schumer will not run in 2028",
        "deck": "The Senate Democratic leader ends a decades-long career "
                "in his party and in New York politics.",
    },
    {
        "label": "SAUDI ARABIA",
        "head": "Houthi drone hits Riyadh tower",
        "deck": "A drone strikes the Faisaliah Tower; no injuries are "
                "reported in the fifth tower attack since November.",
    },
    {
        "label": "ARKANSAS",
        "head": "Tornado injures at least 25",
        "deck": "A twister tears through Siloam Springs early on Sunday "
                "as storms sweep across the South.",
    },
]

BOTTOM_STORIES = [
    {
        "label": "THE GAMBIA",
        "head": "Barrow wins a third term",
        "deck": "The president defeats Ousainou Darboe after Saturday's "
                "marble-ballot vote.",
    },
    {
        "label": "NIGERIA",
        "head": "Gunmen kill at least 72",
        "deck": "Attacks hit seven villages in Plateau state over three "
                "days; no group claims them.",
    },
    {
        "label": "SPACE",
        "head": "China samples an asteroid",
        "deck": "Tianwen-2 lifts grains off Kamo'oalewa; China is the "
                "third nation to sample an asteroid.",
    },
    {
        "label": "MARKETS",
        "head": "Nvidia delays its quarterly report",
        "deck": "It says past assurances on its financial controls "
                "\u201cshould no longer be relied upon\u201d; the filing "
                "is due by 9 December.",
    },
]


def typeface(kind, size):
    """A Liberation font of the requested family, weight and size."""
    return ImageFont.truetype(FACE_PATHS[kind], size)


def split_lines(draw, text, face, width):
    """Greedy word wrap of text to a pixel width; returns the lines."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if draw.textlength(candidate, font=face) <= width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_lines(draw, x, y, lines, face, fill=INK, gap=None):
    """Paint wrapped lines top to bottom; returns the y below them."""
    step = gap if gap is not None else int(face.size * 1.18)
    for line in lines:
        draw.text((x, y), line, font=face, fill=fill)
        y += step
    return y


def story_block(draw, x, y, width, story, sizes):
    """One story: red section label, serif headline, serif deck.

    sizes is (label, headline, headline_leading, deck); returns the
    y just below the deck.
    """
    label_size, head_size, head_gap, deck_size = sizes
    label_face = typeface(("sans", "bold"), label_size)
    draw.text((x, y), story["label"], font=label_face, fill=ACCENT)
    y += int(label_size * 1.5)
    head_face = typeface(("serif", "bold"), head_size)
    y = draw_lines(
        draw, x, y,
        split_lines(draw, story["head"], head_face, width),
        head_face, gap=head_gap,
    )
    deck_face = typeface(("serif", "plain"), deck_size)
    y = draw_lines(
        draw, x, y + 5,
        split_lines(draw, story["deck"], deck_face, width),
        deck_face, gap=int(deck_size * 1.25),
    )
    return y


def horizontal_rule(draw, y, weight=1):
    draw.line([(MARGIN, y), (EDGE, y)], fill=INK, width=weight)


def vertical_rule(draw, x, top, bottom):
    draw.line([(x, top), (x, bottom)], fill=FAINT, width=1)


def globe_mark(draw, cx, cy, radius):
    """A plain line globe next to the title; decoration, not data."""
    draw.ellipse(
        [cx - radius, cy - radius, cx + radius, cy + radius],
        outline=INK, width=3,
    )
    draw.ellipse(
        [cx - int(radius * 0.45), cy - radius,
         cx + int(radius * 0.45), cy + radius],
        outline=INK, width=2,
    )
    draw.line([(cx - radius, cy), (cx + radius, cy)], fill=INK, width=2)
    draw.arc(
        [cx - radius, cy - int(radius * 0.55),
         cx + radius, cy + int(radius * 0.55)],
        200, 340, fill=INK, width=2,
    )
    draw.arc(
        [cx - radius, cy - int(radius * 0.55),
         cx + radius, cy + int(radius * 0.55)],
        20, 160, fill=INK, width=2,
    )


def masthead(draw):
    """Title, date line and tagline, with the double rule beneath."""
    globe_mark(draw, 78, 74, 30)
    title_face = typeface(("serif", "bold"), 92)
    draw.text((118, 18), "THE WORLD", font=title_face, fill=INK)
    date_face = typeface(("sans", "bold"), 27)
    date_text = "MONDAY,  7  DECEMBER  2026"
    date_w = draw.textlength(date_text, font=date_face)
    draw.text(((PAGE - date_w) / 2, 118), date_text, font=date_face, fill=INK)
    tag_face = typeface(("sans", "plain"), 18)
    tag_text = "THE DAY'S WORLD NEWS \u2014 IN ONE IMAGE"
    tag_w = draw.textlength(tag_text, font=tag_face)
    draw.text(((PAGE - tag_w) / 2, 152), tag_text, font=tag_face, fill=MUTED)
    horizontal_rule(draw, 182, weight=4)
    horizontal_rule(draw, 189, weight=1)


def footer(draw):
    """Pearl Harbor note and source line at the foot of the page."""
    note_face = typeface(("sans", "plain"), 16)
    note_text = (
        "Also today: America marks 85 years since Pearl Harbor "
        "\u2014 flags at half-staff nationwide"
    )
    note_w = draw.textlength(note_text, font=note_face)
    draw.text(((PAGE - note_w) / 2, 924), note_text, font=note_face, fill=MUTED)
    horizontal_rule(draw, 952, weight=2)
    foot_face = typeface(("sans", "plain"), 16)
    foot_text = (
        "Sources: Associated Press  \u2022  Wall Street Journal  "
        "\u2022  SpaceNews  \u2022  "
        "All events reported on 6\u20137 December 2026"
    )
    foot_w = draw.textlength(foot_text, font=foot_face)
    draw.text(((PAGE - foot_w) / 2, 966), foot_text, font=foot_face, fill=MUTED)


def main():
    canvas = Image.new("RGB", (PAGE, PAGE), BG)
    draw = ImageDraw.Draw(canvas)
    masthead(draw)

    # Lead row: the Eisenkot coalition takes the wide left column,
    # the F-16 finding the narrow right one, with a divider between.
    top = 206
    story_block(draw, MARGIN, top, 596, LEAD_STORIES[0], (19, 52, 56, 23))
    story_block(draw, 668, top, EDGE - 668, LEAD_STORIES[1], (19, 34, 38, 21))
    vertical_rule(draw, 652, top, 430)

    # Middle row: three equal columns under a heavy rule.
    horizontal_rule(draw, 440, weight=2)
    for x, story in zip((MARGIN, 368, 700), MID_STORIES):
        story_block(draw, x, 458, 300, story, (17, 29, 33, 19))
    vertical_rule(draw, 352, 458, 650)
    vertical_rule(draw, 684, 458, 650)

    # Bottom row: four equal columns under a heavy rule.
    horizontal_rule(draw, 668, weight=2)
    for x, story in zip((MARGIN, 272, 508, 744), BOTTOM_STORIES):
        story_block(draw, x, 686, 220, story, (15, 24, 27, 17))
    for divider in (256, 492, 728):
        vertical_rule(draw, divider, 686, 912)

    footer(draw)
    canvas.save("entry.png", optimize=True)
    print("saved entry.png", canvas.size)


if __name__ == "__main__":
    main()
