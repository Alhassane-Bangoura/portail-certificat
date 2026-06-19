import os
from PIL import Image

img = Image.open('static/certificate_template.png')
width, height = img.size
y = 750

left_x = width // 2
while left_x > 0:
    r, g, b = img.getpixel((left_x, y))[:3]
    if r > 240 and g > 240 and b > 240: # White background means we left the line
        break
    left_x -= 1

right_x = width // 2
while right_x < width:
    r, g, b = img.getpixel((right_x, y))[:3]
    if r > 240 and g > 240 and b > 240:
        break
    right_x += 1

line_width = right_x - left_x
print(f"Line from x={left_x} to x={right_x} (width={line_width}). Percent width: {line_width/width:.3f}")

