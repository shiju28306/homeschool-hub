from pathlib import Path
import math
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
import fitz

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'assets/Kids-Number-Line-Hops-Pack.pdf'
for name, filename in [('Pack', 'DejaVuSans.ttf'), ('PackBold', 'DejaVuSans-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name, '/usr/share/fonts/truetype/dejavu/' + filename))
c = canvas.Canvas(str(OUTPUT), pagesize=A4, invariant=1)
c.setTitle('Number Line Hops to 10 | Homeschool Hub')
c.setAuthor('Homeschool Hub')
W, H = A4
FORWARD = [(2, 3), (4, 2), (1, 3)]
BACKWARD = [(8, -2), (9, -4), (6, -3)]

def text(x, y, message, size=12, bold=False):
    c.setFont('PackBold' if bold else 'Pack', size)
    c.drawString(x, y, message)

def lines(messages, y, size=12, step=22):
    for message in messages:
        text(42, y, message, size)
        y -= step

def start(title, page):
    text(42, H-40, 'HOMESCHOOL HUB  /  FREE PRINTABLE', 10, True)
    text(42, H-78, title, 23, True)
    c.setLineWidth(1.4)
    c.line(42, H-94, W-42, H-94)
    text(42, 28, 'Number Line Hops | Ages about 5-7 | Personal use', 9)
    text(W-80, 28, f'{page} / 4', 9)

def number_line(y, begin, change=0, solved=False, x=67, width=460):
    gap=width/10
    c.setLineWidth(1)
    c.line(x,y,x+width,y)
    for n in range(11):
        px=x+n*gap
        c.line(px,y-4,px,y+4)
        c.setFont('PackBold' if n==begin else 'Pack', 12)
        c.drawCentredString(px,y-23,str(n))
    c.circle(x+begin*gap,y-19,12)
    if solved:
        direction=1 if change>0 else -1
        for n in range(abs(change)):
            xa=x+(begin+n*direction)*gap
            xb=xa+direction*gap
            c.setLineWidth(1.5)
            c.bezier(xa,y+6,xa+(xb-xa)*.25,y+34,xa+(xb-xa)*.75,y+34,xb,y+6)
            vx=(xb-xa)*.25; vy=-28; mag=math.hypot(vx,vy); ux=vx/mag;uy=vy/mag
            path=c.beginPath();path.moveTo(xb,y+6)
            path.lineTo(xb-ux*8-uy*3,y+6-uy*8+ux*3)
            path.lineTo(xb-ux*8+uy*3,y+6-uy*8-ux*3);path.close()
            c.drawPath(path,fill=1,stroke=0)

start('Number Line Hops to 10',1)
lines(['Try 5-10 minutes with a child aged about 5-7.',
       'Recognising 0-10 and counting both ways with help is useful.',
       'An adult reads. The child can point; an adult can write.',
       'Print pages 2-3 in black and white. Answers are on page 4.'],712)
text(42,602,'One hop moves to the next mark',17,True)
lines(['The circled number is the start. Do not count it as a hop.',
       'Forward goes right. Back goes left. Each hop moves by 1.'],570)
text(42,500,'Model: start at 3. Hop forward 2.',14,True)
number_line(437,3,2,True)
text(42,383,'Land on 4, then 5. Two hops: 3 + 2 = 5.',13)
text(42,325,'Model: start at 6. Hop back 2.',14,True)
number_line(262,6,-2,True)
text(42,208,'Land on 5, then 4. Two hops: 6 - 2 = 4.',13)
lines(['Point to the start first. Count aloud only when you move.',
       'Use a finger to make each hop; neat curved lines are optional.',
       'Practise one hop together before trying a longer journey.'],148)
c.showPage()

for page,title,tasks,word in [(2,'1. Hop forward',FORWARD,'forward'),(3,'2. Hop back',BACKWARD,'back')]:
    start(title,page)
    lines(['Start at the circled number. Each hop moves to the next mark.',
           'Use a finger or draw hops. Say or write where you land.'],712)
    for label,y,(begin,change) in zip('ABC',[495,300,105],tasks):
        c.setLineWidth(.8);c.roundRect(42,y,509,169,7)
        text(59,y+137,f'{label}. Start at {begin}. Hop {word} {abs(change)}.',16,True)
        number_line(y+77,begin)
        text(60,y+18,'I land on: __________',14)
    text(42,72,'The starting mark is not a hop. Count once each time you move.',11)
    c.showPage()

start('Answers and parent prompts',4)
for label,y,(begin,change) in zip(['2A','2B','2C','3A','3B','3C'],[664,563,462,361,260,159],FORWARD+BACKWARD):
    direction=1 if change>0 else -1
    landings=', '.join(str(begin+i*direction) for i in range(1,abs(change)+1))
    text(42,y+35,f'{label}: {begin} {"+" if change>0 else "-"} {abs(change)} = {begin+change}. Land on {landings}.',13,True)
    number_line(y,begin,change,True)
text(42,86,'If the answer is one out, point to the start without counting it.',11)
text(42,65,'Then move to the next mark and say "one". Try one item at a time.',11)
c.showPage();c.save()
doc=fitz.open(OUTPUT)
doc[1].get_pixmap(matrix=fitz.Matrix(400/W,400/W)).save(ROOT/'assets/number-line-hops-preview.png')
print(OUTPUT)
