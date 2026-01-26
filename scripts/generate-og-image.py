#!/usr/bin/env python3
"""Generate Open Graph social sharing images."""

from PIL import Image, ImageDraw, ImageFont
import os

OUTPUT_DIR = "public"
LOGO_PATH = "public/logo-512.png"

# Colors
BG_COLOR = (30, 58, 95)  # #1E3A5F - primary
ACCENT_COLOR = (45, 212, 191)  # #2DD4BF - accent
TEXT_COLOR = (255, 255, 255)  # white
MUTED_COLOR = (148, 163, 184)  # #94A3B8

def draw_rounded_rect(draw, coords, radius, fill):
    """Draw a rounded rectangle."""
    x1, y1, x2, y2 = coords
    draw.rectangle([x1 + radius, y1, x2 - radius, y2], fill=fill)
    draw.rectangle([x1, y1 + radius, x2, y2 - radius], fill=fill)
    draw.ellipse([x1, y1, x1 + 2*radius, y1 + 2*radius], fill=fill)
    draw.ellipse([x2 - 2*radius, y1, x2, y1 + 2*radius], fill=fill)
    draw.ellipse([x1, y2 - 2*radius, x1 + 2*radius, y2], fill=fill)
    draw.ellipse([x2 - 2*radius, y2 - 2*radius, x2, y2], fill=fill)

def generate_og_image():
    # Create base image
    width, height = 1200, 630
    img = Image.new('RGB', (width, height), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Draw grid pattern (subtle)
    grid_color = (42, 74, 112)  # slightly lighter than bg
    for x in range(0, width, 60):
        draw.line([(x, 0), (x, height)], fill=grid_color, width=1)
    for y in range(0, height, 60):
        draw.line([(0, y), (width, y)], fill=grid_color, width=1)

    # Draw accent bars
    draw.rectangle([0, 0, width, 8], fill=ACCENT_COLOR)
    draw.rectangle([0, height - 8, width, height], fill=ACCENT_COLOR)

    # Load and place logo
    logo = Image.open(LOGO_PATH).convert('RGBA')
    logo = logo.resize((100, 100), Image.Resampling.LANCZOS)
    img.paste(logo, (80, 160), logo)

    # Try to load a font, fall back to default
    try:
        title_font = ImageFont.truetype("arial.ttf", 48)
        tagline_font = ImageFont.truetype("arial.ttf", 26)
        desc_font = ImageFont.truetype("arial.ttf", 22)
        url_font = ImageFont.truetype("arial.ttf", 18)
        tag_font = ImageFont.truetype("arial.ttf", 14)
    except:
        title_font = ImageFont.load_default()
        tagline_font = title_font
        desc_font = title_font
        url_font = title_font
        tag_font = title_font

    # Draw title
    draw.text((200, 175), "Civic Resilience Guide", fill=TEXT_COLOR, font=title_font)

    # Draw tagline
    draw.text((200, 235), "Know Your Rights. Protect Your Community.", fill=MUTED_COLOR, font=tagline_font)

    # Draw description
    desc_y = 340
    draw.text((80, desc_y), "A nonpartisan resource for understanding constitutional rights,", fill=(203, 213, 225), font=desc_font)
    draw.text((80, desc_y + 32), "civic engagement, and community support.", fill=(203, 213, 225), font=desc_font)

    # Draw topic tags
    tags = ["Know Your Rights", "Take Action", "Protect Democracy", "Community"]
    tag_x = 80
    tag_y = 460
    tag_bg = (45, 212, 191, 38)  # accent with low opacity

    for tag in tags:
        # Calculate tag width
        bbox = draw.textbbox((0, 0), tag, font=tag_font)
        tag_width = bbox[2] - bbox[0] + 40

        # Draw tag background (semi-transparent accent)
        draw_rounded_rect(draw, (tag_x, tag_y, tag_x + tag_width, tag_y + 36), 18, (35, 70, 100))

        # Draw tag text
        draw.text((tag_x + 20, tag_y + 10), tag, fill=ACCENT_COLOR, font=tag_font)

        tag_x += tag_width + 16

    # Draw URL
    draw.text((80, 570), "civic-resilience.com", fill=(100, 116, 139), font=url_font)

    # Save OG image (1200x630)
    og_path = os.path.join(OUTPUT_DIR, "og-image.png")
    img.save(og_path, "PNG", quality=95)
    print(f"Created: {og_path}")

    # Create Twitter image (1200x675 - 16:9)
    twitter_img = Image.new('RGB', (1200, 675), BG_COLOR)
    # Paste the OG image centered vertically
    offset = (675 - 630) // 2
    twitter_img.paste(img, (0, offset))
    # Redraw accent bars for Twitter size
    twitter_draw = ImageDraw.Draw(twitter_img)
    twitter_draw.rectangle([0, 0, 1200, 8], fill=ACCENT_COLOR)
    twitter_draw.rectangle([0, 667, 1200, 675], fill=ACCENT_COLOR)

    twitter_path = os.path.join(OUTPUT_DIR, "twitter-image.png")
    twitter_img.save(twitter_path, "PNG", quality=95)
    print(f"Created: {twitter_path}")

    print("\nOG images generated successfully!")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    generate_og_image()
