import re
import textwrap
import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

MD_PATH = os.path.join(os.path.dirname(__file__), 'PROJECT_ABSTRACT_AND_REPORT.md')
OUT_PDF = os.path.join(os.path.dirname(__file__), 'SmartCare_AI_Abstract.pdf')

with open(MD_PATH, 'r', encoding='utf-8') as f:
    md = f.read()

# Extract the abstract section (heading '## 1. ABSTRACT' or '## 1. ABSTRACT')
m = re.search(r"##\s*1\.\s*ABSTRACT\s*(.*?)\n##\s*", md, re.S | re.I)
if not m:
    # try alternative: '## 1. ABSTRACT' until next '---' or end
    m = re.search(r"##\s*1\.\s*ABSTRACT\s*(.*)", md, re.S | re.I)

abstract_text = ''
if m:
    abstract_text = m.group(1).strip()
else:
    # Fallback: take first 300 words
    abstract_text = ' '.join(md.split()[:300])

# Clean up markdown artifacts
abstract_text = re.sub(r'\n{2,}', '\n\n', abstract_text)
abstract_text = abstract_text.replace('\r\n', '\n')

# Split into paragraphs
paras = [p.strip() for p in abstract_text.split('\n\n') if p.strip()]

# Create PDF
c = canvas.Canvas(OUT_PDF, pagesize=A4)
width, height = A4
margin = 20 * mm
max_width = width - 2 * margin
y = height - margin

# Title
c.setFont('Helvetica-Bold', 14)
c.drawString(margin, y, 'Abstract — SmartCare AI')
y -= 10 * mm

c.setFont('Helvetica', 11)
wrap_width = 100  # characters for textwrap

for para in paras:
    lines = []
    for line in para.split('\n'):
        wrapped = textwrap.wrap(line, width=wrap_width)
        if not wrapped:
            lines.append('')
        else:
            lines.extend(wrapped)
    for ln in lines:
        if y < margin + 15 * mm:
            c.showPage()
            y = height - margin
            c.setFont('Helvetica', 11)
        c.drawString(margin, y, ln)
        y -= 6.5 * mm
    # paragraph gap
    y -= 3 * mm

c.showPage()
c.save()
print('Saved:', OUT_PDF)
