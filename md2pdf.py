#!/usr/bin/env python3
"""Simple PDF generator using reportlab"""

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfgen import canvas
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.units import inch
except ImportError:
    print("Installing reportlab...")
    import subprocess
    subprocess.run(['pip3', 'install', '--break-system-packages', 'reportlab'], check=True)
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfgen import canvas
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.units import inch

import re

EMOJI_PATTERN = re.compile("["
    u"\U0001F600-\U0001F64F" u"\U0001F300-\U0001F5FF" u"\U0001F680-\U0001F6FF"
    u"\U0001F1E0-\U0001F1FF" u"\U00002702-\U000027B0" u"\U000024C2-\U0001F251"
    "]+", flags=re.UNICODE)

def clean_text(text):
    text = EMOJI_PATTERN.sub('', text)
    return text.encode('ascii', 'ignore').decode('ascii')

def create_pdf(md_file, pdf_file):
    # Read and clean markdown
    with open(md_file, 'r') as f:
        content = f.read()
    content = clean_text(content)
    
    # Create PDF
    doc = SimpleDocTemplate(pdf_file, pagesize=letter,
                           rightMargin=72, leftMargin=72,
                           topMargin=72, bottomMargin=18)
    
    styles = getSampleStyleSheet()
    story = []
    
    for line in content.split('\n'):
        line = line.strip()
        if not line:
            story.append(Spacer(1, 0.2*inch))
            continue
        
        if line.startswith('# '):
            p = Paragraph(f"<b>{line[2:]}</b>", styles['Title'])
            story.append(p)
            story.append(Spacer(1, 0.1*inch))
        elif line.startswith('## '):
            p = Paragraph(f"<b>{line[3:]}</b>", styles['Heading1'])
            story.append(p)
            story.append(Spacer(1, 0.05*inch))
        elif line.startswith('### '):
            p = Paragraph(f"<b>{line[4:]}</b>", styles['Heading2'])
            story.append(p)
        elif line.startswith('-'):
            p = Paragraph(f"  - {line[1:]}", styles['Normal'])
            story.append(p)
        else:
            line = line.replace('**', '')
            p = Paragraph(line, styles['Normal'])
            story.append(p)
    
    doc.build(story)
    print(f"PDF created: {pdf_file}")

if __name__ == "__main__":
    import sys
    md_file = sys.argv[1] if len(sys.argv) > 1 else "walmart-ogp-metrics.md"
    pdf_file = sys.argv[2] if len(sys.argv) > 2 else "walmart-ogp-metrics.pdf"
    create_pdf(md_file, pdf_file)
