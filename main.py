"""The fridge at 3 a.m.: the leftovers hold their nightly meeting.

One frame, one joke: inside a dark kitchen fridge, the leftovers have
arranged themselves around a tiny table under the fridge light. The cake
wears sunglasses and pretends it was never touched (a slice is clearly
missing). The milk stands guard. A pickle gives a speech. Drawn with PIL
shapes only, so the program is self-contained and deterministic.
"""

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 900


def font(size):
    for name in ("DejaVuSans-Bold.ttf", "DejaVuSans.ttf"):
        for folder in ("/usr/share/fonts/truetype/dejavu/", ""):
            try:
                return ImageFont.truetype(folder + name, size)
            except OSError:
                continue
    return ImageFont.load_default()


def rounded(draw, box, radius, **kw):
    draw.rounded_rectangle(box, radius=radius, **kw)


def main():
    img = Image.new("RGB", (W, H), (10, 14, 26))
    d = ImageDraw.Draw(img)

    # Fridge cavity and shelves
    rounded(d, (180, 60, 1020, 840), 36, fill=(196, 224, 238),
            outline=(90, 120, 145), width=10)
    d.rectangle((180, 60, 1020, 150), fill=(226, 243, 252))
    d.ellipse((520, 78, 680, 150), fill=(255, 246, 190))
    d.text((600, 112), "3:00 AM", font=font(30), fill=(70, 90, 110),
           anchor="mm")
    for y in (400, 640):
        d.rectangle((205, y, 995, y + 14), fill=(150, 185, 205))

    # Milk standing guard, top shelf
    rounded(d, (270, 200, 380, 400), 14, fill=(250, 250, 248),
            outline=(120, 140, 160), width=5)
    d.polygon([(270, 200), (325, 150), (380, 200)], fill=(235, 240, 245),
              outline=(120, 140, 160))
    d.rectangle((270, 290, 380, 340), fill=(70, 130, 200))
    d.text((325, 315), "MILK", font=font(26), fill="white", anchor="mm")
    d.ellipse((300, 235, 318, 253), fill=(30, 30, 40))
    d.ellipse((332, 235, 350, 253), fill=(30, 30, 40))
    d.line((305, 372, 345, 372), fill=(30, 30, 40), width=5)

    # Cake with sunglasses, slice missing, pretending innocence
    d.pieslice((560, 215, 900, 430), start=25, end=335,
               fill=(248, 205, 225), outline=(180, 110, 150), width=6)
    d.pieslice((560, 215, 900, 430), start=335, end=385,
               fill=(196, 224, 238))
    d.rectangle((640, 285, 760, 318), fill=(25, 25, 35))
    d.rectangle((775, 285, 895, 318), fill=(25, 25, 35))
    d.line((760, 300, 775, 300), fill=(25, 25, 35), width=8)
    d.arc((700, 330, 830, 400), start=15, end=165, fill=(150, 70, 110),
          width=6)
    d.text((730, 468), "the cake was like this when I got here",
           font=font(27), fill=(40, 60, 85), anchor="mm")

    # The meeting table on the bottom shelf
    d.ellipse((330, 690, 870, 790), fill=(120, 80, 55),
              outline=(85, 55, 35), width=6)
    # Pickle giving a speech, standing on a jar
    rounded(d, (430, 600, 510, 700), 12, fill=(210, 235, 210),
            outline=(90, 140, 90), width=5)
    d.ellipse((452, 505, 492, 615), fill=(70, 160, 80),
              outline=(45, 110, 55), width=4)
    d.ellipse((462, 535, 474, 547), fill=(20, 30, 20))
    d.ellipse((478, 535, 490, 547), fill=(20, 30, 20))
    d.arc((460, 545, 492, 575), start=10, end=170, fill=(20, 40, 20),
          width=4)
    d.line((452, 570, 405, 530), fill=(45, 110, 55), width=9)
    d.line((492, 570, 540, 525), fill=(45, 110, 55), width=9)
    # Cheese wedge listening, egg taking notes
    d.polygon([(600, 700), (720, 700), (720, 620)], fill=(250, 205, 70),
              outline=(200, 150, 40))
    for cx, cy, r in ((665, 672, 13), (700, 685, 9), (690, 650, 8)):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(232, 175, 45))
    d.ellipse((770, 600, 850, 700), fill=(252, 248, 238),
              outline=(180, 165, 140), width=5)
    d.ellipse((792, 640, 806, 654), fill=(30, 30, 35))
    d.ellipse((818, 640, 832, 654), fill=(30, 30, 35))
    d.rectangle((795, 672, 845, 712), fill=(255, 255, 255),
                outline=(150, 150, 160), width=3)
    for i in range(3):
        d.line((802, 682 + i * 10, 838, 682 + i * 10),
               fill=(120, 130, 160), width=3)
    d.text((600, 812), "leftovers' meeting: item one, who ate the cake?",
           font=font(30), fill=(40, 60, 85), anchor="mm")
    # Crumbs trail from the cake to the table: the evidence nobody mentions.
    for cx, cy in ((700, 520), (665, 565), (640, 615), (625, 660)):
        d.ellipse((cx - 7, cy - 5, cx + 7, cy + 5), fill=(225, 175, 200))

    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    img.save(out / "entry.png")
    print("wrote", out / "entry.png", img.size)


if __name__ == "__main__":
    main()
