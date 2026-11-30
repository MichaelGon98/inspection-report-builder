"""Draw the app icons (a report page with a photo and ruled comment lines).

Usage:  python tools/make_icons.py
Writes: docs/icons/*.png
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "icons"

NAVY = (31, 78, 121)
PAGE = (255, 255, 255)
HEAD = (234, 242, 248)
PHOTO = (120, 165, 205)
SKY = (196, 220, 240)
RULE = (190, 196, 204)
TITLE = (31, 78, 121)

S = 1024  # drawn large, scaled down


def draw(scale_content: float, rounded: bool) -> Image.Image:
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if rounded:
        d.rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=NAVY)
    else:
        d.rectangle([0, 0, S, S], fill=NAVY)

    # Page, centred; scale_content keeps it inside the maskable safe zone.
    pw, ph = 0.62 * S * scale_content, 0.78 * S * scale_content
    x0, y0 = (S - pw) / 2, (S - ph) / 2
    u = pw / 100  # page units
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], radius=4 * u, fill=PAGE)
    # Title bar and table header
    d.rounded_rectangle([x0 + 9 * u, y0 + 9 * u, x0 + 60 * u, y0 + 15 * u], radius=2 * u, fill=TITLE)
    d.rectangle([x0 + 9 * u, y0 + 22 * u, x0 + 91 * u, y0 + 28 * u], fill=HEAD)

    def row(top: float) -> None:
        # Photo cell (62%) with a little landscape, comments cell (38%) with rules
        px0, px1 = x0 + 9 * u, x0 + 58 * u
        d.rounded_rectangle([px0, top, px1, top + 42 * u], radius=2 * u, fill=SKY)
        d.polygon([(px0, top + 42 * u), (px0 + 16 * u, top + 22 * u), (px0 + 28 * u, top + 34 * u),
                   (px0 + 38 * u, top + 24 * u), (px1, top + 42 * u)], fill=PHOTO)
        d.ellipse([px1 - 13 * u, top + 6 * u, px1 - 5 * u, top + 14 * u], fill=PAGE)
        for k in range(4):
            y = top + 8 * u + k * 9 * u
            d.rectangle([x0 + 63 * u, y, x0 + 91 * u, y + 1.6 * u], fill=RULE)

    row(y0 + 33 * u)
    row(y0 + 81 * u)
    return img


def save(img: Image.Image, size: int, name: str, flatten: bool = False) -> None:
    out = img.resize((size, size), Image.LANCZOS)
    if flatten:
        bg = Image.new("RGB", out.size, NAVY)
        bg.paste(out, mask=out.split()[3])
        out = bg
    out.save(OUT / name, optimize=True)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    std = draw(1.0, rounded=True)
    full = draw(0.78, rounded=False)  # maskable: full bleed, art in the safe zone
    save(std, 192, "icon-192.png")
    save(std, 512, "icon-512.png")
    save(std, 32, "favicon-32.png")
    save(full, 512, "icon-maskable-512.png", flatten=True)
    save(full, 180, "apple-touch-icon.png", flatten=True)
    print("Wrote", ", ".join(sorted(p.name for p in OUT.glob("*.png"))))


if __name__ == "__main__":
    main()
