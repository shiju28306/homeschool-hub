from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
import fitz

ROOT=Path(__file__).resolve().parents[1]
OUTPUT=ROOT/'assets/Kids-Read-the-Balance-Pack.pdf'
for name,filename in [('Pack','DejaVuSans.ttf'),('PackBold','DejaVuSans-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/'+filename))
c=canvas.Canvas(str(OUTPUT),pagesize=A4,invariant=1)
c.setTitle('Read the Balance: Heavier, Lighter or the Same | Homeschool Hub')
c.setAuthor('Homeschool Hub')
W,H=A4

def text(x,y,msg,size=12,bold=False):
    c.setFont('PackBold' if bold else 'Pack',size);c.drawString(x,y,msg)

def lines(messages,y,size=12,step=22):
    for msg in messages:text(42,y,msg,size);y-=step

def start(title,page):
    text(42,H-40,'HOMESCHOOL HUB  /  FREE PRINTABLE',10,True)
    text(42,H-78,title,23,True)
    c.setLineWidth(1.4);c.line(42,H-94,W-42,H-94)
    text(42,28,'Read the Balance | Ages about 5-7 | Personal use',9)
    text(W-80,28,f'{page} / 4',9)

def balance(x,y,left,right,lower):
    # Equal arms, identical pans and ropes: lower names the heavier side.
    tilt=-18 if lower=='left' else 18 if lower=='right' else 0
    c.setLineWidth(1.5)
    p=c.beginPath();p.moveTo(x,y-3);p.lineTo(x-20,y-66);p.lineTo(x+20,y-66);p.close();c.drawPath(p)
    c.line(x-30,y-66,x+30,y-66)
    c.line(x-82,y+tilt,x+82,y-tilt)
    c.circle(x,y,3,fill=1)
    for px,py,label in [(x-82,y+tilt,left),(x+82,y-tilt,right)]:
        c.setLineWidth(.9)
        c.line(px,py,px-34,py-68);c.line(px,py,px+34,py-68)
        pan=c.beginPath();pan.moveTo(px-34,py-68);pan.lineTo(px+34,py-68)
        pan.lineTo(px+26,py-76);pan.lineTo(px-26,py-76);pan.close();c.drawPath(pan)
        c.rect(px-13,py-66,26,24)
        c.setFont('PackBold',12);c.drawCentredString(px,py-60,label)

start('Read the Balance',1)
text(42,712,'Parent guide: heavier, lighter or the same',16,True)
lines(['Try 5-10 minutes with a child aged about 5-7.',
       'These pretend measurements use a correctly working balance.',
       'The two arms are equal and the empty pans are identical.',
       'An adult reads; the child can point or answer aloud.'],680)
text(42,574,'Read the pan positions',17,True)
balance(175,532,'M','N','left')
text(325,515,'Lower pan: heavier',14,True)
text(325,483,'M is heavier than N.',12)
text(325,459,'N is lighter than M.',12)
balance(175,370,'O','P','right')
text(325,353,'Higher pan: lighter',14,True)
text(325,321,'O is lighter than P.',12)
text(325,297,'P is heavier than O.',12)
balance(175,208,'Q','R','same')
text(325,191,'Level pans: same mass',14,True)
text(325,159,'Q and R have the same mass.',11)
text(325,135,'Neither is heavier or lighter.',11)
lines(['Each picture compares new boxes. Use pan position, not box size.',
       'Print pages 2-3 in black and white; answers are on page 4.',
       'No real balance, cutting or child writing is needed.'],92,11,step=20)
c.showPage()

start('1. Compare the boxes',2)
lines(['An adult reads each question. Point, speak or circle an answer.',
       'Use Same when the pans are level. No box is then heavier.'],712)
for n,y,(left,right,lower) in zip('123',[495,300,105],[('A','B','left'),('C','D','right'),('E','F','same')]):
    c.setLineWidth(.8);c.roundRect(42,y,509,169,7)
    text(59,y+140,n,16,True);balance(175,y+112,left,right,lower)
    text(322,y+127,'Which is heavier?',13,True)
    text(322,y+98,f'{left} / {right} / Same',15)
    text(322,y+62,'Which is lighter?',13,True)
    text(322,y+33,f'{left} / {right} / Same',15)
text(42,72,'Compare the two pans on the SAME balance.',11)
c.showPage()

start('2. Check each claim',3)
lines(['An adult reads the claim. Does it match the balance?',
       'Say or circle Yes or No. If No, say what should change.'],712)
claims=[('G','H','left','G is lighter than H.'),('I','J','right','J is heavier than I.'),('K','L','same','K is heavier than L.')]
for n,y,(left,right,lower,claim) in zip('123',[495,300,105],claims):
    c.setLineWidth(.8);c.roundRect(42,y,509,169,7)
    text(59,y+140,n,16,True);balance(175,y+112,left,right,lower)
    text(322,y+124,'Claim:',13,True);text(322,y+95,claim,13)
    text(322,y+58,'Yes / No',16,True)
    text(322,y+27,'Explain or point.',12)
text(42,72,'A lower pan means heavier. A higher pan means lighter.',11)
c.showPage()

start('Answers and parent prompts',4)
text(42,712,'Page 2',17,True)
lines(['1. A is heavier. B is lighter. A is on the lower pan.',
       '2. D is heavier. C is lighter. D is on the lower pan.',
       '3. Same for both questions: E and F have the same mass.',
       'The pans are level, so neither box is heavier or lighter.'],678,13)
text(42,546,'Page 3',17,True)
lines(['1. No. G is heavier than H; G is on the lower pan.',
       'H is lighter than G.',
       '2. Yes. J is heavier than I; J is on the lower pan.',
       'I is lighter than J.',
       '3. No. K and L have the same mass. Neither is heavier.',
       'The pans are level.'],512,13)
text(42,340,'If heavier and lighter get reversed',16,True)
lines(['Point to the lower pan first and say "heavier" together.',
       'Then point to the higher pan and say "lighter".',
       'Return to the models before checking another picture.'],306)
text(42,203,'Keep the comparison fair',17,True)
lines(['Read the pan positions within each picture, not across pictures.',
       'Boxes can look the same size but have different masses.',
       'These diagrams show pretend measurements, not real objects',
       'to test by looking at their size. Try one comparison at a time.'],169)
c.showPage();c.save()
doc=fitz.open(OUTPUT)
doc[1].get_pixmap(matrix=fitz.Matrix(400/W,400/W)).save(ROOT/'assets/read-balance-preview.png')
print(OUTPUT)
