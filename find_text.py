import os
from PIL import Image

img = Image.open('static/certificate_template.png')
# Convert to grayscale
img = img.convert('L')
width, height = img.size

# We want to scan the middle column
center_x = width // 2

# We will scan from top to bottom
# Looking at a vertical slice of width 200 pixels in the center
slice_width = 200
x_start = center_x - slice_width // 2
x_end = center_x + slice_width // 2

dark_rows = []
for y in range(height):
    dark_pixels = 0
    for x in range(x_start, x_end):
        if img.getpixel((x, y)) < 200: # Threshold for darkness
            dark_pixels += 1
    if dark_pixels > 5:
        dark_rows.append(y)

# Find continuous bands of dark rows
bands = []
current_band = []
for y in dark_rows:
    if not current_band:
        current_band.append(y)
    elif y == current_band[-1] + 1:
        current_band.append(y)
    else:
        # Check if the gap is small (e.g. within the same line)
        if y - current_band[-1] < 10:
            current_band.append(y)
        else:
            bands.append((current_band[0], current_band[-1]))
            current_band = [y]
if current_band:
    bands.append((current_band[0], current_band[-1]))

print(f"Image dimensions: {width}x{height}")
for start, end in bands:
    # Convert y to percent from bottom
    start_pct = 1.0 - (start / height)
    end_pct = 1.0 - (end / height)
    print(f"Band at pixel {start}-{end}. Percent from bottom: {end_pct:.3f} to {start_pct:.3f}")

