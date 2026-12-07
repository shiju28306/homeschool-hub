from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
import fitz

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'assets/Kids-Two-Rule-Sorting-Pack.pdf'
for name, filename in [('Pack', 'DejaVuSans.ttf'), ('PackBold', 'DejaVuSans-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name, '/usr/share/fonts/truetype/dejavu/' + filename))
c = canvas.Canvas(str(OUTPUT), pagesize=A4, invariant=1)
c.setTitle('Sort by Two Rules: Shape and Size | Homeschool Hub')
c.setAuthor('Homeschool Hub')
W, H = A4
CARDS = [('A','Small','Circle'),('B','Large','Square'),('C','Large','Circle'),('D','Small','Square'),
         ('E','Small','Square'),('F','Large','Circle'),('G','Small','Circle'),('H','Large','Square')]
CHECKS = [('I','Small','Circle','Small','Square'),('J','Large','Square','Large','Square'),
          ('K','Large','Circle','Small','Circle')]

def text(x,y,msg,size=12,bold=False):
    c.setFont('PackBold' if bold else 'Pack',size);c.drawString(x,y,msg)

def lines(messages,y,size=12,step=22):
    for msg in messages:
        text(42,y,msg,size);y-=step

def start(title,page):
    text(42,H-40,'HOMESCHOOL HUB  /  FREE PRINTABLE',10,True)
    text(42,H-78,title,23,True)
    c.setLineWidth(1.4);c.line(42,H-94,W-42,H-94)
    text(42,28,'Sort by Two Rules | Ages about 4-6 | Personal use',9)
    text(W-80,28,f'{page} / 4',9)

def shape(x,y,size,kind):
    side=24 if size=='Small' else 48
    c.setLineWidth(1.6)
    if kind=='Circle':c.circle(x,y,side/2)
    else:c.rect(x-side/2,y-side/2,side,side)

def table(y,model=False,answers=False):
    x=145;w=360;h=200
    c.setLineWidth(.8);c.rect(x,y,w,h)
    c.line(x+180,y,x+180,y+h);c.line(x,y+100,x+w,y+100)
    text(195,y+h+21,'Circle',15,True);text(378,y+h+21,'Square',15,True)
    text(62,y+147,'Small',14,True);text(62,y+47,'Large',14,True)
    if model:
        shape(x+90,y+150,'Small','Circle')
        shape(x+270,y+50,'Large','Square')
    if answers:
        for xx,yy,label in [(x+90,y+150,'A, G'),(x+270,y+150,'D, E'),
                            (x+90,y+50,'C, F'),(x+270,y+50,'B, H')]:
            c.setFont('PackBold',19);c.drawCentredString(xx,yy-6,label)

start('Sort by Two Rules',1)
text(42,712,'Parent guide: shape and size',17,True)
lines(['Try 5-10 minutes with a child aged about 4-6.',
       'First practise sorting by shape, then by size, separately.',
       'An adult reads the labels and records the card letters.',
       'The child can point. No child reading or cutting is needed.',
       'Print pages 2-3 in black and white. Answers are on page 4.'],680)
text(42,540,'Check BOTH rules before choosing a box',17,True)
table(300,model=True)
lines(['Small circle: Small row AND Circle column.',
       'Large square: Large row AND Square column.',
       'Only these two examples are placed in this model.'],260,13)
text(42,161,'Use the same small and large sizes',16,True)
lines(['All small shapes are the same width; all large shapes are wider.',
       'Ask: What shape? Small or large? Which box matches BOTH?',
       'Use a finger to follow the row and column to their shared box.'],128)
c.showPage()

start('1. Sort the eight cards',2)
lines(['Look at each card. Choose its size row AND its shape column.',
       'Point to the box. An adult can write the card letter there.'],712)
for i,(label,size,kind) in enumerate(CARDS):
    x=105+(i%4)*128;y=600-(i//4)*120
    c.setLineWidth(.8);c.roundRect(x-50,y-45,100,100,5)
    text(x-40,y+34,label,14,True);shape(x,y-3,size,kind)
table(155)
text(42,102,'Use every letter A-H once. Each box will have two letters.',12)
text(42,80,'No cutting: the cards stay on this page.',12)
c.showPage()

start('2. Check the chosen boxes',3)
lines(['An adult reads each chosen box. Look at the shape beside it.',
       'Does it match BOTH the row and column? Say Yes or No.'],712)
for y,(label,size,kind,row,col) in zip([495,300,105],CHECKS):
    c.setLineWidth(.8);c.roundRect(42,y,509,169,7)
    text(60,y+136,label,17,True);shape(135,y+83,size,kind)
    text(230,y+130,'Chosen box:',13,True)
    text(230,y+99,row+' row',16)
    text(230,y+73,col+' column',16)
    text(230,y+28,'Matches both?  Yes / No',15,True)
text(42,72,'If No, point to the correct box in the table on page 2.',11)
c.showPage()

start('Answers and parent prompts',4)
text(42,712,'Page 2: each letter belongs in one box',16,True)
table(450,answers=True)
text(42,406,'Page 3',17,True)
lines(['I: No. It is a small circle, so use Small row, Circle column.',
       'J: Yes. The large square matches Large row, Square column.',
       'K: No. It is a large circle, so use Large row, Circle column.'],372)
text(42,263,'If only one rule was used',17,True)
lines(['For I, the size fits but the shape does not: it is not a square.',
       'For K, the shape fits but the size does not: it is not small.',
       'Point to the shape first, then compare its size with another.',
       'Say both words together: small circle, or large circle.',
       'Return to one-rule sorting if two rules feel too much today.',
       'An adult can write the letters while the child points.'],229)
c.showPage();c.save()
doc=fitz.open(OUTPUT)
doc[1].get_pixmap(matrix=fitz.Matrix(400/W,400/W)).save(ROOT/'assets/two-rule-sorting-preview.png')
print(OUTPUT)
