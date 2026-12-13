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
# Keep the copyable setup request identical to the one in the README.
readme = (root / "README.md").read_text()
# A lab may have replaced its README. In that case retain the guide's copy.
section = readme.partition("## Set up with an AI agent")[2].partition("\n## ")[0]
setup = re.search(r"^```text\n.+?^```$", section, re.MULTILINE | re.DOTALL)
if setup:
    prefix, count = re.subn(r"^```text\n.*?^```$", lambda _: setup.group(), prefix,
                            flags=re.MULTILINE | re.DOTALL)
    if count != 1:
        raise ValueError("Expected one setup request in the illustrated guide.")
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
    # The Lab Orchestrator controls card dispatch under the human mandate.
    edge([(249,168),(249,151)])
    edge([(120,140),(187,140)])
    edge([(249,130),(249,122),(155,122),(155,114)])
    edge([(249,122),(342,122),(342,114)])
    edge([(155,93),(155,83),(217,83),(217,76)])
    edge([(342,93),(342,83),(278,83),(278,76)])
    edge([(249,55),(249,32)])
    edge([(168,21),(60,21),(60,122),(137,122),(137,134),(187,134)])
    edge([(330,21),(352,21)])
    edge([(472,21),(493,21),(493,178),(307,178)])
    edge([(318,69),(356,69)])
    edge([(356,58),(318,58)])
    node(191,168,116,"Human owner")
    node(187,130,125,"Lab Orchestrator")
    node(12,130,108,"Literature Watch")
    node(84,93,142,"Main Research Lead")
    node(271,93,142,"Exploratory Research Lead")
    node(180,55,138,"Independent Review")
    node(356,52,112,"Originating lead repairs")
    node(168,11,162,"Signed closeouts + replay")
    node(352,11,120,"Publication Planning")
    d.add(String(67,52,"Dispatch gate",fontSize=8,fillColor=teal))
    d.add(String(67,41,"and roster check",fontSize=8,fillColor=teal))
    return d

story = []
lines = source.read_text().splitlines()
i = 0
while i < len(lines):
    line = lines[i]; i += 1
    if not line or line == ">": continue
    if line.startswith("```"):
        start = i
        while lines[i] != "```": i += 1
        if line == "```mermaid":
            story.append(workflow())
        elif line == "```text":
            request = "<br/>".join(escape(row) for row in lines[start:i])
            story.append(Paragraph(request, ParagraphStyle(
                "setup", fontName="Helvetica", fontSize=10, leading=14, textColor=ink,
                backColor=colors.HexColor("#e4f1ed"), borderPadding=9,
                leftIndent=9, rightIndent=9, spaceBefore=11, spaceAfter=16)))
        else:
            raise ValueError(f"Unsupported guide block: {line}")
        i += 1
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
        if title in ("Start a new project","How to read a research update","A reusable AGENTS.md","How sessions run","Choose the next test","Reusable prompts") or (level == 3 and title.startswith(("2. ", "4. "))):
            story.append(PageBreak())
        story.append(paragraph(title,22 if level==1 else 16 if level==2 else 13,
                               26 if level==1 else 20,"Times-Bold",space=8))
    else:
        quoted = line.startswith("> ")
        story.append(paragraph(line[2:] if quoted or line.startswith("- ") else line,
                               leading=13.5 if quoted else 14.2, inset=9 if quoted else 0))
def footer(canvas, doc):
    canvas.setStrokeColor(teal); canvas.line(45,37,567,37)
    canvas.setFillColor(teal); canvas.setFont("Helvetica",8)
    canvas.drawString(45,23,"Banach’s Table   /   Research lab architecture")
    canvas.drawRightString(567,23,str(doc.page))
doc = SimpleDocTemplate(str(source.with_suffix(".pdf")), pagesize=letter, title="Banach’s Table: A playbook for AI-assisted mathematical research",
                        author="Joshua Campbell (ThingEngineer)", leftMargin=43,rightMargin=43,topMargin=38,bottomMargin=49)
doc.build(story,onFirstPage=footer,onLaterPages=footer)
