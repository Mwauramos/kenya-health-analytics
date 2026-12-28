from io import BytesIO
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4

def generate_report(rows,disease,year):
    buf=BytesIO()
    c=Canvas(buf,pagesize=A4)
    c.setTitle('Synthetic county counts')
    c.setFillColorRGB(.05,.22,.27)
    c.rect(0,695,596,147,fill=1,stroke=0)
    c.setFillColorRGB(1,1,1)
    c.setFont('Helvetica-Bold',12)
    c.drawString(35,803,'KENYA    /    SIMULATED DATA ONLY')
    c.setFont('Helvetica-Bold',21)
    c.drawString(35,764,f'{disease}  |  {year}')
    c.setFont('Helvetica',12)
    c.drawString(35,728,f'{rows.cases.sum():,} simulated cases across {len(rows)} county labels')
    c.setFillColorRGB(.05,.22,.27)
    for offset in (35,311):
        c.setFont('Helvetica-Bold',11)
        c.drawString(offset,663,'County')
        c.drawRightString(offset+223,663,'Cases')
    for i,item in enumerate(rows.itertuples()):
        x,y=35+276*(i//24),636-22*(i%24)
        c.setFont('Helvetica',11)
        c.drawString(x,y,item.county)
        c.drawRightString(x+223,y,f'{item.cases:,}')
    c.setFont('Helvetica-Bold',11)
    c.drawString(35,78,'These generated values do not describe actual health outcomes.')
    c.save()
    return buf.getvalue()
