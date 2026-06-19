import os
from PIL import Image

img = Image.open('static/certificate_template.png')
width, height = img.size

center_x = width // 2

lines = []
for y in range(height):
    r, g, b = img.getpixel((center_x, y))[:3]
    if r > 200 and g > 200 and b < 100: # Yellowish
        lines.append(y)

if lines:
    print(f"Yellow line found around y={lines[0]} to {lines[-1]}")
    start_pct = 1.0 - (lines[0] / height)
    end_pct = 1.0 - (lines[-1] / height)
    print(f"Percent from bottom: {end_pct:.3f} to {start_pct:.3f}")
else:
    print("No yellow line found in center")
