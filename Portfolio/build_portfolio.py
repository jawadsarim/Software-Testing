"""Builds the final portfolio PDF in the theme of the QA bug report (Arial, navy accent, header and footer rules).
Put the submitted QA, QC and QM PDFs and the certs/ folder next to this script, then run it."""
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from pypdf import PdfReader, PdfWriter, PageObject, Transformation
import io
D = './'
QA = D + 'B22110106080_Syed_Sarim_Jawad_Zaidi_QA.pdf'; QC = D + 'B22110106080_Syed_Sarim_Jawad_Zaidi_QC.pdf'
QM = D + 'QM_Assignment01_Quality_Engineering_Business_Statistics.pdf'
NAME, SEAT = 'Syed Sarim Jawad Zaidi', 'B22110106080'
NAVY = HexColor('#1F3A5F'); GREY = HexColor('#555555'); BORDER = HexColor('#B8C2CC'); LABEL = HexColor('#EEF2F7')
W, H = A4; LM = 62.4; RM = W - 62.4
n = {k: len(PdfReader(v).pages) for k, v in (('qa', QA), ('qc', QC), ('qm', QM))}

# page plan
p = {}; cur = 3
p['1'] = cur; cur += 1
p['1a'] = cur; cur += 1; qm0 = cur; cur += n['qm']
p['1b'] = cur; cur += 1; qc0 = cur; cur += n['qc']
p['1c'] = cur; cur += 1
p['2'] = cur; cur += 1; qa0 = cur; cur += n['qa']
p['3'] = cur; cur += 1 + 5
total = cur - 1

def stamp(c, pageno):
    c.setStrokeColor(NAVY); c.setLineWidth(0.8)
    c.setFont('Helvetica', 8); c.setFillColor(GREY)
    c.drawString(LM, H - 40, 'CSSE 604 Software Testing — Final Portfolio'); c.drawRightString(RM, H - 40, SEAT)
    c.line(LM, H - 46, RM, H - 46)
    c.line(LM, 48, RM, 48)
    c.drawString(LM, 36, NAME); c.drawRightString(RM, 36, 'Page %d of %d' % (pageno, total))
def page(fn, pageno, frame=True):
    b = io.BytesIO(); c = canvas.Canvas(b, pagesize=A4)
    if frame: stamp(c, pageno)
    fn(c); c.showPage(); c.save(); b.seek(0); return PdfReader(b).pages[0]
def heading(c, y, t, size=16):
    c.setFont('Helvetica-Bold', size); c.setFillColor(NAVY); c.drawString(LM, y, t)
def centered(c, y, t, size, bold=False, col=NAVY):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica', size); c.setFillColor(col); c.drawCentredString(W / 2, y, t)
def divider(title, sub=None, note=None):
    def f(c):
        heading(c, H - 120, title, 22)
        if sub: c.setFont('Helvetica', 12); c.setFillColor(GREY); c.drawString(LM, H - 148, sub)
        if note: c.setFont('Helvetica', 10); c.setFillColor(GREY); c.drawString(LM, H - 170, note)
    return f
def details_table(c, y, rows, x0=LM + 8, w=W - 2 * (LM + 8), lw=0.38):
    rh = 18; lx = x0 + w * lw
    c.setStrokeColor(BORDER); c.setLineWidth(0.6)
    for i, (k, v) in enumerate(rows):
        top = y - i * rh
        c.setFillColor(LABEL); c.rect(x0, top - rh, lx - x0, rh, fill=1, stroke=0)
        c.setFillColor(white); c.rect(lx, top - rh, x0 + w - lx, rh, fill=1, stroke=0)
        c.rect(x0, top - rh, w, rh, fill=0, stroke=1); c.line(lx, top, lx, top - rh)
        c.setFillColor(HexColor('#111111')); c.setFont('Helvetica-Bold', 9); c.drawString(x0 + 6, top - 12.5, k)
        c.setFont('Helvetica', 9); c.drawString(lx + 6, top - 12.5, v)
def title(c):
    centered(c, H - 200, 'Department of Computer Science (UBIT), University of Karachi', 14, True)
    centered(c, H - 218, 'CSSE 604 — Software Testing  |  Morning Program 2026', 11, col=HexColor('#111111'))
    centered(c, H - 290, 'Final Portfolio', 28, True)
    centered(c, H - 312, 'Quality Control, Quality Assurance and Certificates', 14, col=HexColor('#111111'))
    details_table(c, H - 380, [('Submitted by', NAME), ('Seat number', SEAT), ('Email ID', 'zaidisarim9@gmail.com'),
                               ('Contact number', '0333 3024614'), ('Submitted to', 'Sir Hussain Saleem'),
                               ('Repository', 'github.com/jawadsarim/Software-Testing')])
def toc(c):
    heading(c, H - 100, 'Table of Contents')
    rows = [('1. Quality Control', p['1'], 0), ('1a. Numericals: Assignment 01, Chapter 10 problems', p['1a'], 1),
            ('1b. Simulation and QC report', p['1b'], 1), ('1c. Micro and macro datasets', p['1c'], 1),
            ('2. Quality Assurance report', p['2'], 0), ('3. Certificates of online sessions (5)', p['3'], 0)]
    y = H - 135
    for t, pg, lvl in rows:
        x = LM + 14 * lvl; c.setFont('Helvetica', 10); c.setFillColor(HexColor('#111111')); c.drawString(x, y, t)
        tw = c.stringWidth(t, 'Helvetica', 10); pw = c.stringWidth(str(pg), 'Helvetica', 10)
        dots = '.' * int((RM - pw - (x + tw) - 8) / c.stringWidth('.', 'Helvetica', 10))
        c.setFillColor(GREY); c.drawString(x + tw + 4, y, dots); c.setFillColor(HexColor('#111111')); c.drawRightString(RM, y, str(pg)); y -= 20
def c2(c):
    heading(c, H - 120, '1c. Micro and macro datasets', 22)
    L = [('Both analyses are in the QC report (1b); this page shows where to find them.', 0), ('', 0),
         ('Micro (small data): the 100 defects of the QA report', 1),
         ('QC report Section 5, pages %d to %d of this portfolio' % (qc0 + 14, qc0 + 16), 0),
         ('Pareto by count and by weighted risk, p chart, verification', 0),
         ('Script: QC-Report/micro/qc_micro.m (Appendix C of the report)', 0), ('', 0),
         ('Macro (big data): SECOM semiconductor data, 1,567 runs, 590 sensors', 1),
         ('QC report Section 6, pages %d to %d of this portfolio' % (qc0 + 16, qc0 + 20), 0),
         ('p chart, x-bar and R charts for two sensors, acceptance sampling, verification', 0),
         ('Script: QC-Report/macro/qc_macro.m (Appendix D of the report)', 0), ('', 0),
         ('Definitions of micro and macro as explained by Sir Hussain Saleem, 6 December 2026.', 0)]
    y = H - 170
    for t, b in L:
        c.setFont('Helvetica-Bold' if b else 'Helvetica', 10.5); c.setFillColor(NAVY if b else HexColor('#111111')); c.drawString(LM, y, t); y -= 19

w = PdfWriter(); no = [0]
def add(pg): w.add_page(pg); no[0] += 1
add(page(title, 1, frame=False)); add(page(toc, 2))
add(page(divider('1. Quality Control', 'Chapter 10, Levin and Rubin: Statistics for Management'), 3))
add(page(divider('1a. Numericals', 'Assignment 01: Quality Engineering and Business Statistics'), 4))
for pg in PdfReader(QM).pages: add(pg)
add(page(divider('1b. Simulation and QC Report', 'Octave simulation, charts, micro and macro analysis'), p['1b']))
for pg in PdfReader(QC).pages: add(pg)
add(page(c2, p['1c']))
add(page(divider('2. Quality Assurance Report', 'Hyundai Nishat Motors website: 100 tested defects'), p['2']))
for pg in PdfReader(QA).pages: add(pg)
add(page(divider('3. Certificates', 'Five online training sessions attended'), p['3']))
for i in range(1, 6):
    src = PdfReader('certs/%d.pdf' % i).pages[0]
    sw, sh = float(src.mediabox.width), float(src.mediabox.height)
    TW, TH = 841.89, 595.28; k = min(TW / sw, TH / sh)
    pg = PageObject.create_blank_page(width=TW, height=TH)
    pg.merge_transformed_page(src, Transformation().scale(k, k).translate((TW - sw * k) / 2, (TH - sh * k) / 2))
    add(pg)
assert len(w.pages) == total, (len(w.pages), total)
w.add_metadata({'/Title': 'CSSE 604 Final Portfolio - Syed Sarim Jawad Zaidi', '/Author': NAME})
w.compress_identical_objects()
w.write(D + 'B22110106080_Syed_Sarim_Jawad_Zaidi_Portfolio.pdf'); print(total, p)
