from io import BytesIO
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit
from data import LABELS, NOTES, DATA, SOURCES
from rebuild import URL

def generate_report(focus, key):
    stream = BytesIO()
    c = Canvas(stream,pagesize=A4,invariant=1)
    c.setTitle(f"{focus} | KDHS 2022")
    def line(x,y,text,size=11,bold=False,colour="#143653"):
        c.setFillColor(colour)
        c.setFont("Helvetica-Bold" if bold else "Helvetica",size)
        c.drawString(x,y,text)
    line(44,784,"KENYA   /   COUNTY HEALTH EXPLORER                                      KDHS   2022",11,True,"#137199")
    line(44,732,focus,30,True)
    line(44,698,LABELS[key],17,True)
    for i,s in enumerate(simpleSplit(NOTES[key],"Helvetica",11,485)):
        line(44,670-i*15,s)
    for x,s in zip([44,308,385,454],["Indicator","County","Kenya","Gap (pp)"]):
        line(x,590,s,11,True)
    for i,k in enumerate(LABELS):
        v,n = DATA.loc[focus,k], DATA.loc["Kenya",k]
        for x,s in zip([44,308,385,454],[LABELS[k],f"{v:.1f}%",f"{n:.1f}%",f"{v-n:+.1f}"]):
            line(x,558-31*i,s,11,key==k)
    line(44,242,"Reading the estimates",13,True)
    lines = ["Percentages refer to usual residents. The gap is county minus Kenya in percentage points.",
             "Sufficiency is a separate question. Do not add it to water service categories.",
             "Estimates are rounded. Differences have not been tested for statistical significance.",
             "Source: KNBS and ICF, Kenya DHS 2022, Volume 1, Tables 16.2C, 16.4C and 16.7C."]
    for i,s in enumerate(lines):
        line(44,211-20*i,s,10)
    line(44,99,"Open the selected table in the survey report",11,True,"#137199")
    c.linkURL(URL+"#page="+str(SOURCES[key][1]),(44,93,290,115))
    c.save()
    return stream.getvalue()
