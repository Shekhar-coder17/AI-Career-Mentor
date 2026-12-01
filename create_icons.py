
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ICON_DIR = BASE_DIR / "static" / "icons"
ICON_DIR.mkdir(parents=True, exist_ok=True)


def create_icon(size, filename, maskable=False):
    img = Image.new("RGB", (size, size))
    draw = ImageDraw.Draw(img)

    # Purple-blue gradient background
    for y in range(size):
        for x in range(size):
            ratio = (x + y) / (2 * size)

            r = int(80 - ratio * 35)
            g = int(35 + ratio * 20)
            b = int(210 + ratio * 40)

            draw.point((x, y), fill=(r, g, b))

    # Safe padding for maskable icon
    scale = 0.72 if maskable else 0.90
    center = size / 2
    unit = size * scale

    # Graduation cap
    cap_top = center - unit * 0.27
    cap_left = center - unit * 0.42
    cap_right = center + unit * 0.42

    cap = [
        (center, cap_top),
        (cap_right, cap_top + unit * 0.18),
        (center, cap_top + unit * 0.36),
        (cap_left, cap_top + unit * 0.18)
    ]

    draw.polygon(cap, fill="white")

    # Cap base
    draw.polygon([
        (center - unit * 0.27, cap_top + unit * 0.24),
        (center + unit * 0.27, cap_top + unit * 0.24),
        (center + unit * 0.23, cap_top + unit * 0.42),
        (center - unit * 0.23, cap_top + unit * 0.42)
    ], fill="#E0E7FF")

    # Tassel
    draw.line(
        [
            (cap_right, cap_top + unit * 0.18),
            (cap_right + unit * 0.04, cap_top + unit * 0.42)
        ],
        fill="#FDE047",
        width=max(2, size // 90)
    )

    draw.ellipse(
        (
            cap_right + unit * 0.015,
            cap_top + unit * 0.39,
            cap_right + unit * 0.07,
            cap_top + unit * 0.45
        ),
        fill="#FDE047"
    )

    # Font
    font_path = "C:/Windows/Fonts/arialbd.ttf"

    try:
        ai_font = ImageFont.truetype(
            font_path, int(size * 0.24)
        )
        name_font = ImageFont.truetype(
            font_path, int(size * 0.075)
        )
    except OSError:
        ai_font = ImageFont.load_default()
        name_font = ImageFont.load_default()

    # AI text
    ai_text = "AI"
    bbox = draw.textbbox((0, 0), ai_text, font=ai_font)
    text_width = bbox[2] - bbox[0]

    draw.text(
        (center - text_width / 2, center + unit * 0.08),
        ai_text,
        fill="white",
        font=ai_font
    )

    # Career Mentor text
    label = "CAREER MENTOR"
    bbox = draw.textbbox((0, 0), label, font=name_font)
    label_width = bbox[2] - bbox[0]

    draw.text(
        (center - label_width / 2, center + unit * 0.40),
        label,
        fill="white",
        font=name_font
    )

    # Save valid PNG
    output = ICON_DIR / filename
    img.save(output, format="PNG", optimize=True)

    print(f"Created: {output} ({size}x{size})")


create_icon(192, "icon-192.png")
create_icon(512, "icon-512.png")
create_icon(512, "icon-maskable-512.png", maskable=True)

print("\nAll app icons created successfully!")
