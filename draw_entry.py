from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
PAPER, INK, RED = "#f4efe4", "#1a1a1a", "#c0392b"
FD = "/usr/share/fonts/truetype/dejavu"
BOLD, REG = f"{FD}/DejaVuSans-Bold.ttf", f"{FD}/DejaVuSans.ttf"
STORIES = (
    ("CAIRO TANKER FIRE\n31 DEAD", "Fuel tanker blaze kills 31", "flame"),
    ("SHENZHOU-24 FIRST\nFOREIGN ASTRONAUT", "Pakistani joins Tiangong crew", "rocket"),
    ("US TARIFFS HIT 14\nCHINA +20%", "New duties cover 14 partners", "gavel"),
    ("KYIV HITS REFINERIES\nDRONE WAR SPREADS", "Russian sites hit as drones spread", "drone"),
    ("EBOLA TEAMS FLEE\nEASTERN CONGO", "Fighting halts response", "bio"),
    ("ATHENS: 14K MARCH\n24H COST STRIKE", "14,000 march; 24h cost strike", "fist"),
    ("ABREGO GARCIA\nLEAVES FOR SPAIN", "Macy's parade hit by storm", "case"),
    ("ESA IMAGES ASTEROID\n'COMPLETE CHAOS'", "ESA sees smashed asteroid", "asteroid"),
)


def fit_text(draw, text, font_path, max_w, start_size):
    size = start_size
    while size > 10:
        font = ImageFont.truetype(font_path, size)
        if max(draw.textlength(line, font=font) for line in text.splitlines()) <= max_w:
            return font
        size -= 1
    return ImageFont.truetype(font_path, size)


def draw_icon(draw, kind, x, y):
    p = lambda pts: [(x + a, y + b) for a, b in pts]
    if kind == "flame":
        draw.polygon(p([(44, 3), (59, 22), (60, 39), (76, 47), (82, 67), (68, 85),
                        (39, 87), (14, 74), (10, 55), (24, 35), (27, 51), (38, 39)]), fill=RED)
        draw.polygon(p([(42, 43), (52, 57), (47, 73), (34, 78), (24, 67), (31, 54)]), fill="white")
    elif kind == "rocket":
        draw.polygon(p([(32, 46), (16, 76), (32, 68), (35, 60)]), fill=RED, outline=INK, width=2)
        draw.polygon(p([(58, 46), (74, 76), (58, 68), (55, 60)]), fill=RED, outline=INK, width=2)
        draw.polygon(p([(45, 2), (61, 28), (58, 66), (45, 78), (32, 66), (29, 28)]),
                     fill=RED, outline=INK, width=2)
        draw.ellipse((x + 37, y + 23, x + 53, y + 39), fill="white", outline=INK, width=2)
        draw.line((x + 38, y + 72, x + 52, y + 84), fill=RED, width=5)
    elif kind == "gavel":
        draw.line((x + 20, y + 72, x + 66, y + 26), fill=RED, width=10)
        draw.polygon(p([(55, 6), (86, 23), (76, 40), (45, 23)]), fill=RED)
        draw.line((x + 13, y + 82, x + 35, y + 82), fill=RED, width=8)
    elif kind == "drone":
        for a, b, c, e in ((16, 18, 43, 45), (74, 18, 47, 45), (16, 70, 43, 45), (74, 70, 47, 45)):
            draw.line((x + a, y + b, x + c, y + e), fill=RED, width=6)
        for a, b in ((8, 10), (66, 10), (8, 62), (66, 62)):
            draw.ellipse((x + a, y + b, x + a + 18, y + b + 12), outline=RED, width=4)
        draw.ellipse((x + 35, y + 35, x + 55, y + 55), fill=RED)
    elif kind == "bio":
        draw.ellipse((x + 13, y + 13, x + 77, y + 77), outline=RED, width=6)
        for a, b in ((37, 10), (12, 54), (65, 54)):
            draw.ellipse((x + a, y + b, x + a + 13, y + b + 13), fill=RED)
        draw.ellipse((x + 36, y + 36, x + 54, y + 54), outline=RED, width=5)
    elif kind == "fist":
        draw.polygon(p([(16, 58), (18, 32), (29, 25), (37, 31), (36, 18), (48, 15),
                        (57, 26), (66, 22), (76, 33), (74, 61), (64, 77), (33, 79), (18, 69)]), fill=RED)
        for a, b, c, e in ((31, 34, 31, 51), (45, 27, 45, 50), (58, 34, 58, 51)):
            draw.line((x + a, y + b, x + a, y + c), fill=PAPER, width=3)
    elif kind == "case":
        draw.rounded_rectangle((x + 14, y + 25, x + 76, y + 80), radius=6, fill=RED)
        draw.rounded_rectangle((x + 32, y + 10, x + 58, y + 32), radius=4, outline=RED, width=6)
        draw.line((x + 32, y + 28, x + 32, y + 78), fill=PAPER, width=4)
        draw.line((x + 58, y + 28, x + 58, y + 78), fill=PAPER, width=4)
    else:
        draw.polygon(p([(17, 35), (31, 13), (58, 9), (76, 27), (78, 54), (61, 78),
                        (32, 79), (12, 60)]), fill=RED)
        draw.ellipse((x + 30, y + 27, x + 43, y + 40), fill=PAPER)
        draw.ellipse((x + 53, y + 48, x + 64, y + 59), fill=PAPER)
        draw.line((x + 3, y + 25, x + 15, y + 30), fill=RED, width=4)
        draw.line((x + 80, y + 67, x + 89, y + 73), fill=RED, width=4)


def main():
    os.makedirs("app", exist_ok=True)
    image = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(image)
    tracked = " ".join("THE WORLD — WEDNESDAY")
    draw.text((W / 2, 25), tracked, font=ImageFont.truetype(REG, 16), fill=INK, anchor="ma")
    draw.text((W / 2, 88), "25 NOVEMBER 2026", font=ImageFont.truetype(BOLD, 72), fill=RED, anchor="mm")
    draw.line((28, 139, 996, 139), fill=INK, width=1)
    draw.line((28, 147, 996, 147), fill=RED, width=2)
    for index, (headline, detail, kind) in enumerate(STORIES):
        x = 28 + (index % 2) * 498
        y = 158 + (index // 2) * 202
        draw.rectangle((x, y, x + 470, y + 193), outline=INK, width=1)
        draw_icon(draw, kind, x + 18, y + 51)
        head_font = fit_text(draw, headline, BOLD, 340, 30)
        detail_font = fit_text(draw, detail, REG, 340, 18)
        draw.multiline_text((x + 118, y + 29), headline, font=head_font, fill=INK, spacing=4)
        draw.text((x + 118, y + 143), detail, font=detail_font, fill=RED)
    draw.rectangle((0, 970, W, H), fill=INK)
    draw.text((W / 2, 997), "EVERY STORY FIRST REPORTED 25 NOVEMBER 2026 · WORLD EDITION",
              font=ImageFont.truetype(BOLD, 17), fill=PAPER, anchor="mm")
    image.save("app/entry.png", optimize=True)


if __name__ == "__main__":
    main()
