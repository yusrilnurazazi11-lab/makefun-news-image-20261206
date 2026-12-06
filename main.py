from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (13, 22, 38)
PANEL = (22, 36, 58)
INK = (244, 247, 251)
MUTED = (176, 190, 211)
ACCENT = (255, 190, 64)
RED = (235, 87, 87)
GREEN = (94, 234, 160)
BLUE = (96, 165, 250)

HEADLINES = [
    ("PAKISTAN", "Eight killed in Reko Diq mine attack", RED),
    ("HORMUZ", "Five tankers reported on fire, Iran says", ACCENT),
    ("UNITED STATES", "First military execution since 1961", BLUE),
    ("CHINA", "Highway tunnel fire kills 26 in Fujian", RED),
    ("GAMBIA", "Marble-ballot election results due", GREEN),
    ("SCIENCE", "Gaia releases 2-billion-star map", BLUE),
    ("INDONESIA", "Papua death toll rises to 62", ACCENT),
]


def output_dir() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def font(size: int, bold: bool = False):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def main() -> None:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 150], fill=(8, 14, 26))
    d.text((48, 34), "SUNDAY 6 DECEMBER 2026", font=font(42, True), fill=INK)
    d.text((48, 88), "The world in one day", font=font(30, False), fill=ACCENT)
    d.ellipse([842, 28, 976, 162], outline=BLUE, width=5)
    d.arc([858, 42, 960, 148], 20, 320, fill=GREEN, width=4)
    d.line([850, 95, 968, 95], fill=BLUE, width=3)
    d.line([909, 34, 909, 156], fill=BLUE, width=3)

    y = 178
    label_font = font(24, True)
    head_font = font(34, True)
    for label, headline, color in HEADLINES:
        d.rounded_rectangle([44, y, 980, y + 104], radius=18, fill=PANEL)
        d.rectangle([44, y, 58, y + 104], fill=color)
        d.text((78, y + 14), label, font=label_font, fill=color)
        lines = wrap(d, headline, head_font, 850)
        ty = y + 44
        for line in lines[:2]:
            d.text((78, ty), line, font=head_font, fill=INK)
            ty += 38
        y += 118

    d.text((48, 996), "6 DEC 2026 • ONE DAY, MANY FRONTS", font=font(22, True), fill=MUTED)
    img.save(output_dir() / "entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
