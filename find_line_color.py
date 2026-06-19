import os
from PIL import Image

img = Image.open('static/certificate_template.png')
width, height = img.size

# The yellow line is between the name and the paragraph.
# Name bottom ~0.44. Paragraph top ~0.40.
# Let's scan y from 0.40 to 0.44 in the center to find the line.

y_start = int(height * (1.0 - 0.44))
y_end = int(height * (1.0 - 0.40))
center_x = width // 2

for y in range(y_start, y_end):
    r, g, b = img.getpixel((center_x, y))[:3]
    # The line is probably not white.
    if r < 250 or g < 250 or b < 250:
        print(f"Line found at y={y} ({1.0 - y/height:.3f} from bottom). Color: RGB({r}, {g}, {b})")

