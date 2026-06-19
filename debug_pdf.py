import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape, A4

A4_WIDTH, A4_HEIGHT = landscape(A4)
template_path = os.path.join('static', 'certificate_template.png')

c = canvas.Canvas("debug.pdf", pagesize=(A4_WIDTH, A4_HEIGHT))
c.drawImage(template_path, 0, 0, width=A4_WIDTH, height=A4_HEIGHT)

c.setStrokeColorRGB(1, 0, 0)
c.setFillColorRGB(1, 0, 0)
c.setFont("Helvetica", 10)

for percent in range(10, 95, 5):
    y = A4_HEIGHT * (percent / 100.0)
    c.line(0, y, A4_WIDTH, y)
    c.drawString(10, y + 2, f"{percent}%")

for percent in range(35, 65, 1):
    y = A4_HEIGHT * (percent / 100.0)
    c.setStrokeColorRGB(0, 0, 1)
    c.line(0, y, A4_WIDTH, y)
    c.setFillColorRGB(0, 0, 1)
    c.drawString(30, y + 2, f"{percent}%")

c.save()
print("debug.pdf generated")
