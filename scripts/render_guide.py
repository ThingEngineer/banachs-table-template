"""Refresh embedded prompt copies and export the guide. Requires ReportLab."""
from pathlib import Path
import math
import re
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import letter
from reportlab.graphics.shapes import Drawing, Line, Rect, String
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, PageBreak, Spacer

root = Path(__file__).resolve().parents[1]
source = root / "docs/research-workflow.md"
prefix = source.read_text().split("### 1. ", 1)[0].rstrip()
parts = [prefix]
for i, path in enumerate(sorted((root / "prompts").glob("*.md")), 1):
    title, body = path.read_text().strip().split("\n", 1)
    quoted = "\n".join("> " + line if line else ">" for line in body.strip().splitlines())
    parts.append(f"### {i}. {title[2:]}\n\n{quoted}")
source.write_text("\n\n".join(parts) + "\n")

teal = colors.HexColor("#215f60")
ink = colors.HexColor("#1e3339")
def paragraph(line, size=10.5, leading=14.2, font="Helvetica", space=6, inset=0):
    line = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", escape(line))
    return Paragraph(line, ParagraphStyle("p", fontName=font, fontSize=size, leading=leading,
                     textColor=ink, spaceAfter=space, leftIndent=inset))

def workflow():
    d = Drawing(510, 192)
    def edge(points):
        for (x, y), (u, v) in zip(points, points[1:]):
            d.add(Line(x,y,u,v,strokeColor=teal,strokeWidth=.8))
        a = math.atan2(v-y, u-x)
        for off in [-.55,.55]:
            d.add(Line(u,v,u-5*math.cos(a+off),v-5*math.sin(a+off),strokeColor=teal))
    def node(x,y,w,title):
        d.add(Rect(x,y,w,21,rx=4,ry=4,fillColor=colors.HexColor("#e4f1ed"),strokeColor=None))
        d.add(String(x+w/2,y+7,title,fontName="Helvetica-Bold",fontSize=8.4,textAnchor="middle",fillColor=ink))
    # Coordinates in points. Return edges run outside the two research lanes.
    edge([(256,164),(256,158),(170,158),(170,148)])
    edge([(256,158),(374,158),(374,148)])
    edge([(95,174),(110,174),(110,148)])
    edge([(45,164),(45,25),(114,25)])
    edge([(170,127),(170,112)])
    edge([(106,101),(84,101),(84,138),(97,138)])
    edge([(170,91),(170,75)])
    edge([(374,127),(374,75)])
    for x in (170,374):
        edge([(x,54),(x,35)])
    edge([(190,54),(330,35)])
    edge([(351,54),(210,35)])
    edge([(114,24),(9,24),(9,189),(257,189),(257,185)])
    edge([(429,24),(494,24),(494,175),(308,175)])
    node(2,164,93,"Sources / corrections")
    node(205,164,103,"Human owner")
    node(97,127,146,"Orchestrator + specialists")
    node(323,127,102,"Side research")
    node(106,91,128,"Fresh review / fixed commit")
    node(109,54,122,"Reviewed disposition")
    node(312,54,124,"Side board + evidence")
    node(114,14,109,"Progress check")
    node(319,14,110,"Publication monitor")
    d.add(String(59,116,"Repair",fontSize=7,fillColor=teal))
    return d

story = []
lines = source.read_text().splitlines()
i = 0
while i < len(lines):
    line = lines[i]; i += 1
    if not line or line == ">": continue
    if line.startswith("```"):
        while lines[i] != "```": i += 1
        i += 1
        story.append(workflow())
    elif line.startswith("|"):
        rows = [line]
        while i < len(lines) and lines[i].startswith("|"):
            rows.append(lines[i]); i += 1
        cells = [[paragraph(s.strip(),9,11.6,space=0) for s in row.strip("|").split("|")]
                 for row in rows if "---" not in row]
        table = Table(cells,colWidths=[103,211,199])
        table.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#e4f1ed")),
                                   ("VALIGN",(0,0),(-1,-1),"TOP"),
                                   ("LINEBELOW",(0,0),(-1,-1),.35,colors.lightgrey)]))
        story.append(table)
    elif line.startswith("#"):
        level = len(line)-len(line.lstrip("#")); title = line[level+1:]
        if title in ("Start a new project","A reusable AGENTS.md","Choose the next test","Reusable prompts") or title.startswith(("2. Assess","4. Screen")):
            story.append(PageBreak())
        story.append(paragraph(title,22 if level==1 else 16 if level==2 else 13,
                               26 if level==1 else 20,"Times-Bold",space=8))
    else:
        quoted = line.startswith("> ")
        story.append(paragraph(line[2:] if quoted or line.startswith("- ") else line,inset=9 if quoted else 0))
def footer(canvas, doc):
    canvas.setStrokeColor(teal); canvas.line(45,37,567,37)
    canvas.setFillColor(teal); canvas.setFont("Helvetica",8)
    canvas.drawString(45,23,"Banach’s Table   /   Research lab architecture")
    canvas.drawRightString(567,23,str(doc.page))
doc = SimpleDocTemplate(str(source.with_suffix(".pdf")), pagesize=letter, title="Banach’s Table: A playbook for AI-assisted mathematical research",
                        leftMargin=43,rightMargin=43,topMargin=38,bottomMargin=49)
doc.build(story,onFirstPage=footer,onLaterPages=footer)
