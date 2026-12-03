#!/usr/bin/env python3
"""Build the front page image for 'The World Today - Thursday 3 December 2026'.

Draws a newspaper front page (1024x1024 PNG) using only the Python standard
library. No network, no randomness, no timestamps, no external assets: the
same command always produces byte-identical output.

Usage: python3 tools/build_image.py [output.png]
"""

import struct
import sys
import zlib

WIDTH = 1024
HEIGHT = 1024

# ---------------------------------------------------------------------------
# 5x7 bitmap font. Each glyph is 7 rows of 5 bits ("1" = ink).
# ---------------------------------------------------------------------------
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "a": ("00000", "00000", "01110", "00001", "01111", "10001", "01111"),
    "b": ("10000", "10000", "11110", "10001", "10001", "10001", "11110"),
    "c": ("00000", "00000", "01110", "10000", "10000", "10001", "01110"),
    "d": ("00001", "00001", "01111", "10001", "10001", "10001", "01111"),
    "e": ("00000", "00000", "01110", "10001", "11111", "10000", "01110"),
    "f": ("00110", "01001", "01000", "11110", "01000", "01000", "01000"),
    "g": ("00000", "01111", "10001", "10001", "01111", "00001", "01110"),
    "h": ("10000", "10000", "11110", "10001", "10001", "10001", "10001"),
    "i": ("00100", "00000", "01100", "00100", "00100", "00100", "01110"),
    "j": ("00010", "00000", "00110", "00010", "00010", "10010", "01100"),
    "k": ("10000", "10000", "10010", "10100", "11000", "10100", "10010"),
    "l": ("01100", "00100", "00100", "00100", "00100", "00100", "01110"),
    "m": ("00000", "00000", "11010", "10101", "10101", "10101", "10101"),
    "n": ("00000", "00000", "11110", "10001", "10001", "10001", "10001"),
    "o": ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
    "p": ("00000", "00000", "11110", "10001", "10001", "11110", "10000"),
    "q": ("00000", "00000", "01111", "10001", "10001", "01111", "00001"),
    "r": ("00000", "00000", "10110", "11001", "10000", "10000", "10000"),
    "s": ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
    "t": ("01000", "01000", "11100", "01000", "01000", "01001", "00110"),
    "u": ("00000", "00000", "10001", "10001", "10001", "10011", "01101"),
    "v": ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
    "w": ("00000", "00000", "10001", "10101", "10101", "10101", "01010"),
    "x": ("00000", "00000", "10001", "01010", "00100", "01010", "10001"),
    "y": ("00000", "00000", "10001", "10001", "01111", "00001", "01110"),
    "z": ("00000", "00000", "11111", "00010", "00100", "01000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    ";": ("00000", "01100", "00000", "00000", "01100", "00100", "01000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
}

INK = (0, 0, 0)
PAPER = (255, 255, 255)
GREY = (90, 90, 90)


class Canvas:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.pixels = bytearray(PAPER * (width * height))

    def set_pixel(self, x, y, color):
        if 0 <= x < self.width and 0 <= y < self.height:
            i = (y * self.width + x) * 3
            self.pixels[i:i + 3] = bytes(color)

    def fill_rect(self, x, y, w, h, color):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set_pixel(xx, yy, color)

    def hline(self, x, y, w, color=INK, thick=1):
        self.fill_rect(x, y, w, thick, color)

    def vline(self, x, y, h, color=INK, thick=1):
        self.fill_rect(x, y, thick, h, color)

    def rect(self, x, y, w, h, color=INK, thick=1):
        self.hline(x, y, w, color, thick)
        self.hline(x, y + h - thick, w, color, thick)
        self.vline(x, y, h, color, thick)
        self.vline(x + w - thick, y, h, color, thick)

    def text_width(self, text, scale):
        return len(text) * 6 * scale

    def draw_text(self, text, x, y, scale, color=INK):
        cx = x
        for ch in text:
            glyph = FONT.get(ch)
            if glyph is None:
                raise ValueError("no glyph for character: %r" % ch)
            for row in range(7):
                bits = glyph[row]
                for col in range(5):
                    if bits[col] == "1":
                        self.fill_rect(cx + col * scale, y + row * scale,
                                       scale, scale, color)
            cx += 6 * scale
        return cx

    def draw_text_centered(self, text, cx, y, scale, color=INK):
        x = cx - self.text_width(text, scale) // 2
        return self.draw_text(text, x, y, scale, color)

    def wrap(self, text, max_width, scale):
        """Greedy word wrap; returns a list of lines that fit max_width."""
        words = text.split(" ")
        lines = []
        current = ""
        for word in words:
            trial = word if not current else current + " " + word
            if self.text_width(trial, scale) <= max_width:
                current = trial
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)
        return lines

    def draw_wrapped(self, text, x, y, max_width, scale, color=INK,
                     line_gap=4):
        lines = self.wrap(text, max_width, scale)
        for line in lines:
            self.draw_text(line, x, y, scale, color)
            y += 7 * scale + line_gap
        return y


# ---------------------------------------------------------------------------
# PNG encoding (deterministic: fixed filter, fixed compression level).
# ---------------------------------------------------------------------------
def write_png(canvas, path):
    raw = bytearray()
    stride = canvas.width * 3
    for y in range(canvas.height):
        raw.append(0)  # filter: none
        start = y * stride
        raw += canvas.pixels[start:start + stride]

    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", canvas.width, canvas.height,
                       8, 2, 0, 0, 0)  # 8-bit, truecolour
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)


# ---------------------------------------------------------------------------
# The front page.
# ---------------------------------------------------------------------------
LEAD_HEADLINE = ("RUSSIAN STRIKES KILL 25 ACROSS UKRAINE; "
                 "GERMAN EMBASSY IN KYIV DAMAGED")
LEAD_BODY = ("Russian drone and missile attacks killed at least 25 people "
             "across Ukraine on Wednesday and damaged the German embassy "
             "and the National Opera House in Kyiv, officials said. At "
             "least 10 people died in the capital, where an 80-year-old "
             "orchestra musician was among the dead. Germany said no "
             "embassy staff were hurt, and Berlin vowed it would not be "
             "intimidated. The strikes came a day after shrapnel damaged "
             "the British ambassador's residence in Kyiv.")

STORIES = [
    ("UNITED STATES",
     "CONGRESS SENDS EPSTEIN FILES BILL TO TRUMP",
     "The U.S. Senate unanimously passed the Epstein Files Transparency "
     "Act II on Wednesday, a day after the House approved it 419-4. The "
     "bill lets survivors, states and lawmakers sue the Justice Department "
     "over withheld Epstein records. It now awaits President Trump's "
     "signature."),
    ("MIDDLE EAST",
     "TANKER HITS MINE IN STRAIT OF HORMUZ",
     "An oil tanker exploded and caught fire after hitting a sea mine "
     "while leaving the Strait of Hormuz, Iran's Revolutionary Guard navy "
     "said. The vessel was said to be taking an unauthorised southern "
     "route under U.S. air cover. No casualties were reported."),
    ("SOUTH ASIA",
     "NEPAL DECLARES 3,915 FLOOD MISSING DEAD",
     "Nepal has declared nearly 4,000 people missing since August's "
     "floods officially dead, raising the confirmed death toll to 5,366, "
     "disaster officials said. The floods were among the worst in the "
     "country's recent history."),
    ("TECHNOLOGY",
     "HUANG FACES SENATE OVER CHIPS IN CHINA",
     "Nvidia chief Jensen Huang faces a public Senate Banking hearing on "
     "Thursday over how the company's AI chips reached China despite "
     "export controls, after hours of closed-door testimony from his top "
     "lawyer."),
    ("ASIA",
     "KIM ENDS FIRST STATE VISIT TO CHINA",
     "North Korea's Kim Jong Un ended his first state visit to China, "
     "with Beijing and Pyongyang pledging closer ties. The trip was seen "
     "as a show of unity as both countries face pressure from Washington."),
    ("MIDDLE EAST",
     "HOUTHI MISSILE DEBRIS WOUNDS FOUR IN RIYADH",
     "Debris from an intercepted Houthi missile injured four people in "
     "Riyadh, officials said. A separate drone strike in Yemen killed "
     "four children, underscoring the war's toll on civilians."),
]

STRIP_HEADLINE = "BAD BUNNY TOPS SPOTIFY WRAPPED FOR A RECORD FIFTH TIME"
STRIP_BODY = ("Spotify named Bad Bunny its most-streamed artist of 2026, a "
              "record fifth time at No. 1, in its annual Wrapped recap.")

FOOTER = ("Sources: BBC News, NPR, Reuters, Al Jazeera, Associated Press. "
          "Headlines as reported on Thursday 3 December 2026.")


def draw_skyline(canvas, x, y, w, h):
    """A simple black skyline silhouette: Kyiv's historic centre."""
    canvas.fill_rect(x, y, w, h, PAPER)
    base = y + h
    # Buildings of varying heights (fixed, deterministic).
    heights = [52, 78, 64, 96, 58, 84, 70, 110, 62, 88, 56, 74]
    bw = w // len(heights)
    for i, bh in enumerate(heights):
        bx = x + i * bw
        canvas.fill_rect(bx + 1, base - bh, bw - 2, bh, INK)
    # Opera house dome in the middle: a stepped dome.
    dx = x + w // 2 - 14
    canvas.fill_rect(dx, base - 118, 28, 8, INK)
    canvas.fill_rect(dx + 4, base - 126, 20, 8, INK)
    canvas.fill_rect(dx + 8, base - 132, 12, 6, INK)
    canvas.fill_rect(dx + 12, base - 138, 4, 6, INK)
    # Windows punched out of the silhouette.
    for i, bh in enumerate(heights):
        bx = x + i * bw
        for wy in range(base - bh + 8, base - 6, 14):
            canvas.fill_rect(bx + 4, wy, 3, 5, PAPER)
    # A few stars above the skyline.
    for sx, sy in [(x + 20, y + 12), (x + w - 30, y + 18), (x + w // 2 + 60, y + 8)]:
        canvas.fill_rect(sx, sy, 3, 3, INK)
        canvas.fill_rect(sx - 3, sy + 1, 9, 1, INK)
        canvas.fill_rect(sx + 1, sy - 3, 1, 9, INK)


def build(path):
    canvas = Canvas(WIDTH, HEIGHT)
    margin = 36
    content_w = WIDTH - 2 * margin
    x0 = margin

    # Masthead.
    canvas.draw_text_centered("THE WORLD TODAY", WIDTH // 2, 18, 7)
    canvas.hline(x0, 78, content_w, INK, 3)
    canvas.hline(x0, 84, content_w, INK, 1)

    # Dateline.
    canvas.draw_text("EST. MMXXVI", x0, 96, 1, GREY)
    canvas.draw_text_centered("THURSDAY, DECEMBER 3, 2026", WIDTH // 2, 94, 2)
    canvas.draw_text("PRICE: ONE DAY", WIDTH - margin - canvas.text_width("PRICE: ONE DAY", 1), 96, 1, GREY)
    canvas.hline(x0, 122, content_w, INK, 1)

    # Lead story.
    y = 136
    canvas.draw_text("UKRAINE WAR - THE LEAD STORY", x0, y, 1, GREY)
    y += 16
    y = canvas.draw_wrapped(LEAD_HEADLINE, x0, y, content_w, 3, line_gap=5)
    y += 8
    lead_text_w = 600
    body_end = canvas.draw_wrapped(LEAD_BODY, x0, y, lead_text_w, 2, line_gap=5)
    # Illustration box on the right of the lead body.
    box_x = x0 + lead_text_w + 24
    box_w = WIDTH - margin - box_x
    box_h = 148
    canvas.rect(box_x, y, box_w, box_h, INK, 2)
    draw_skyline(canvas, box_x + 4, y + 4, box_w - 8, box_h - 28)
    canvas.draw_text_centered("KYIV'S HISTORIC CENTRE", box_x + box_w // 2,
                              y + box_h - 18, 1, GREY)
    y = max(body_end, y + box_h) + 10

    # Divider before the grid.
    canvas.hline(x0, y, content_w, INK, 2)
    y += 14

    # Grid: 2 columns x 3 rows.
    col_w = (content_w - 24) // 2
    row_h = 156
    for row in range(3):
        row_y = y + row * row_h
        for col in range(2):
            story = STORIES[row * 2 + col]
            kicker, headline, body = story
            sx = x0 + col * (col_w + 24)
            canvas.draw_text(kicker, sx, row_y, 1, GREY)
            hy = canvas.draw_wrapped(headline, sx, row_y + 16, col_w, 2,
                                     line_gap=3)
            canvas.draw_wrapped(body, sx, hy + 6, col_w, 1, line_gap=4)
            if col == 0:
                canvas.vline(sx + col_w + 12, row_y, row_h - 18, GREY, 1)
        if row < 2:
            canvas.hline(x0, row_y + row_h - 8, content_w, GREY, 1)
    y = y + 3 * row_h + 4

    # Bottom strip: culture story, full width.
    canvas.hline(x0, y, content_w, INK, 2)
    y += 12
    canvas.draw_text("CULTURE", x0, y, 1, GREY)
    y += 16
    y = canvas.draw_wrapped(STRIP_HEADLINE, x0, y, content_w, 2, line_gap=3)
    y = canvas.draw_wrapped(STRIP_BODY, x0, y + 4, content_w, 1, line_gap=4)

    # Footer.
    canvas.hline(x0, HEIGHT - 52, content_w, INK, 1)
    canvas.draw_text_centered(FOOTER, WIDTH // 2, HEIGHT - 40, 1, GREY)
    canvas.draw_text_centered("THE WORLD TODAY - ONE DAY. THE WHOLE WORLD.",
                              WIDTH // 2, HEIGHT - 26, 1, GREY)

    assert y < HEIGHT - 52, "layout overflow: y=%d" % y
    write_png(canvas, path)


def main(argv):
    out = argv[1] if len(argv) > 1 else "entry.png"
    build(out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
