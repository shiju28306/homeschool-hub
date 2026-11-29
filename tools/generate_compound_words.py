from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
import fitz

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'assets/Kids-Compound-Word-Listening-Pack.pdf'
for name, filename in [('Pack', 'DejaVuSans.ttf'), ('PackBold', 'DejaVuSans-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name, '/usr/share/fonts/truetype/dejavu/' + filename))
c = canvas.Canvas(str(OUTPUT), pagesize=A4, invariant=1)
c.setTitle('Take a Word Apart: Compound Word Listening | Homeschool Hub')
c.setAuthor('Homeschool Hub')
W, H = A4
FIRST = [('football', 'foot', 'ball'), ('toothbrush', 'tooth', 'brush'), ('raincoat', 'rain', 'coat')]
LAST = [('snowman', 'man', 'snow'), ('sunflower', 'flower', 'sun'), ('bedroom', 'room', 'bed')]

def text(x, y, message, size=12, bold=False):
    c.setFont('PackBold' if bold else 'Pack', size)
    c.drawString(x, y, message)

def lines(messages, y, size=12, x=42, step=22):
    for message in messages:
        text(x, y, message, size)
        y -= step

def start(title, page):
    text(42, H - 40, 'HOMESCHOOL HUB  /  FREE PRINTABLE', 10, True)
    text(42, H - 78, title, 23, True)
    c.setLineWidth(1.4)
    c.line(42, H - 94, W - 42, H - 94)
    text(42, 28, 'Take a Word Apart | Ages about 4-6 | Personal use', 9)
    text(W - 80, 28, f'{page} / 4', 9)

start('Take a Word Apart', 1)
text(42, 712, 'Parent guide: compound word listening', 17, True)
lines(['Try 5-10 minutes with a child aged about 4-6.',
       'An adult reads aloud. The child only needs to listen and speak.',
       'No child reading, writing, cutting or equipment is needed.',
       'Print pages 2-3 in black and white; answers are on page 4.'], 680)
text(42, 558, 'First, explain the game', 17, True)
lines(['Some words are made from two whole words.',
       'Cup and cake make cupcake. We can say one part on its own.',
       'We are taking away a whole word part, not just a sound.'], 525)
text(42, 430, 'Model it aloud', 17, True)
lines(['Say: "Listen: cupcake. Cup ... cake."',
       'Say: "Cupcake without cup leaves cake."',
       'Then try: "Cupcake without cake leaves cup."',
       'Explain: we can leave out the first part or the last part.'], 396, 13)
text(42, 274, 'Help before you ask', 17, True)
lines(['Check that your child knows each practice word and its parts.',
       'Explain any unfamiliar word, or skip that item today.',
       'Read each whole word naturally, then ask the printed question.',
       'If needed, say both parts slowly and repeat the question.',
       'Accept the spoken word. An adult can help say it clearly.',
       'Try one item at a time and stop while it is still enjoyable.'], 240)
c.showPage()

for page, title, tasks in [(2, '1. Leave out the first part', FIRST), (3, '2. Leave out the last part', LAST)]:
    start(title, page)
    lines(['Adult: read each prompt aloud. Child: say the word that is left.',
           'There is no need for the child to read the printed words.'], 712)
    for label, y, (word, remove, answer) in zip('ABC', [495, 300, 105], tasks):
        c.setLineWidth(0.8)
        c.roundRect(42, y, 509, 169, 7)
        text(60, y + 135, label, 17, True)
        text(94, y + 135, 'Say: "Listen: ' + word + '."', 16, True)
        text(60, y + 92, 'Ask: "Say ' + word + ' without ' + remove + '."', 15)
        text(60, y + 57, '"What word is left?"', 15)
        text(60, y + 22, 'Listen, think, then say it.', 12)
    text(42, 72, 'If this is hard, say the two parts slowly. Model the answer if needed.', 11)
    c.showPage()

start('Answers and parent prompts', 4)
text(42, 712, 'Page 2: leave out the first part', 17, True)
lines(['A: football without foot leaves ball.',
       'B: toothbrush without tooth leaves brush.',
       'C: raincoat without rain leaves coat.'], 678, 13)
text(42, 575, 'Page 3: leave out the last part', 17, True)
lines(['A: snowman without man leaves snow.',
       'B: sunflower without flower leaves sun.',
       'C: bedroom without room leaves bed.'], 541, 13)
text(42, 438, 'If your child says the whole word', 17, True)
lines(['Model the two parts: "Foot ... ball. Leave out foot. Ball is left."',
       'Repeat together. Then return to an easier item or stop.',
       'Do not treat a supported answer as an independent answer.'], 404)
text(42, 307, 'If your child leaves out the wrong part', 17, True)
lines(['Say both parts again, in order. Name the part to leave out.',
       'For snowman: "Snow ... man. Leave out man. Snow is left."',
       'On page 3 we leave out the LAST part, so the first part stays.'], 273)
text(42, 176, 'Keep the goal small', 17, True)
lines(['We are listening for whole word parts, not counting syllables',
       'or deleting single sounds. This is a listening game, not a test.',
       'A familiar word and a clear adult model help the child join in.'], 142)
c.showPage()
c.save()
doc = fitz.open(OUTPUT)
doc[1].get_pixmap(matrix=fitz.Matrix(400 / W, 400 / W)).save(ROOT / 'assets/compound-word-listening-preview.png')
print(OUTPUT)
