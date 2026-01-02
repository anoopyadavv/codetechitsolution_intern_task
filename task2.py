from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

file = open("data.txt")
data = file.readlines()

c = canvas.Canvas("report.pdf", pagesize=A4)
text = c.beginText(40, 800)

text.setFont("Helvetica", 12)
text.textLine("Student Report\n")

for line in data:
    name, marks = line.strip().split(",")
    text.textLine(f"Name: {name} | Marks: {marks}")

c.drawText(text)
c.save()
