import os
from PIL import Image

img = Image.open('static/certificate_template.png')
img = img.convert('L')
width, height = img.size

dark_rows = []
for y in range(height):
    dark_pixels = 0
    # Scan from 20% to 80% of width
    for x in range(int(width * 0.2), int(width * 0.8)):
        if img.getpixel((x, y)) < 200:
            dark_pixels += 1
    if dark_pixels > 5:
        dark_rows.append(y)

bands = []
current_band = []
for y in dark_rows:
    if not current_band:
        current_band.append(y)
    elif y == current_band[-1] + 1:
        current_band.append(y)
    else:
        if y - current_band[-1] < 15: # slightly larger gap
            current_band.append(y)
        else:
            bands.append((current_band[0], current_band[-1]))
            current_band = [y]
if current_band:
    bands.append((current_band[0], current_band[-1]))

for start, end in bands:
    start_pct = 1.0 - (start / height)
    end_pct = 1.0 - (end / height)
    print(f"Band at pixel {start}-{end}. Percent from bottom: {end_pct:.3f} to {start_pct:.3f}")
