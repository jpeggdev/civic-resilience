#!/usr/bin/env python3
"""Generate all favicon and app icon sizes from a source image."""

from PIL import Image
import os

# Source image
SOURCE = "public/logo-512.png"
OUTPUT_DIR = "public"

# Favicon sizes
FAVICON_SIZES = [16, 32, 96]

# App icon sizes
APP_ICON_SIZES = [
    (180, "apple-touch-icon.png"),
    (192, "android-chrome-192x192.png"),
    (512, "android-chrome-512x512.png"),
]

def generate_icons():
    # Open source image
    img = Image.open(SOURCE)

    # Ensure RGBA mode
    if img.mode != 'RGBA':
        img = img.convert('RGBA')

    print(f"Source image: {SOURCE} ({img.size[0]}x{img.size[1]})")

    # Generate favicon PNGs
    for size in FAVICON_SIZES:
        output_path = os.path.join(OUTPUT_DIR, f"favicon-{size}x{size}.png")
        resized = img.resize((size, size), Image.Resampling.LANCZOS)
        resized.save(output_path, "PNG")
        print(f"Created: {output_path}")

    # Generate app icons
    for size, filename in APP_ICON_SIZES:
        output_path = os.path.join(OUTPUT_DIR, filename)
        resized = img.resize((size, size), Image.Resampling.LANCZOS)
        resized.save(output_path, "PNG")
        print(f"Created: {output_path}")

    # Generate favicon.ico (multi-resolution)
    ico_sizes = [(16, 16), (32, 32), (48, 48)]
    ico_images = [img.resize(size, Image.Resampling.LANCZOS) for size in ico_sizes]
    ico_path = os.path.join(OUTPUT_DIR, "favicon.ico")
    ico_images[0].save(ico_path, "ICO", sizes=ico_sizes)
    print(f"Created: {ico_path} (multi-resolution)")

    # Update favicon.svg with the shield design
    svg_content = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none">
  <circle cx="16" cy="16" r="15" fill="#1E3A5F"/>
  <path d="M16 5 L26 9 L26 17 C26 22 22 26 16 28 C10 26 6 22 6 17 L6 9 L16 5Z"
        fill="#1E3A5F" stroke="#2DD4BF" stroke-width="1.5"/>
  <path d="M11 16 L14 19 L21 12"
        fill="none" stroke="#2DD4BF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''

    svg_path = os.path.join(OUTPUT_DIR, "favicon.svg")
    with open(svg_path, 'w') as f:
        f.write(svg_content)
    print(f"Updated: {svg_path}")

    print("\nAll icons generated successfully!")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    generate_icons()
