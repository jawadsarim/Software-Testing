from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter
import io
D='/home/claude/out/form/'
QA=D+'B22110106080_Syed_Sarim_Jawad_Zaidi_QA.pdf'; QC=D+'B22110106080_Syed_Sarim_Jawad_Zaidi_QC.pdf'
QM=D+'QM_Assignment01_Quality_Engineering_Business_Statistics.pdf'
n={k:len(PdfReader(v).pages) for k,v in (('qa',QA),('qc',QC),('qm',QM))}
W,H=A4
ink=HexColor('#1f2a44'); grey=HexColor('#555555')
def page(fn):
    b=io.BytesIO(); c=canvas.Canvas(b,pagesize=A4); fn(c); c.showPage(); c.save(); b.seek(0); return PdfReader(b).pages[0]
def centered(c,y,t,size,font='Helvetica',col=ink):
    c.setFont(font,size); c.setFillColor(col); c.drawCentredString(W/2,y,t)
def divider(title,sub=None,note=None):
    def f(c):
        c.setFillColor(ink); c.rect(0,H/2-10,W,4,fill=1,stroke=0)
        centered(c,H/2+30,title,26,'Helvetica-Bold')
        if sub: centered(c,H/2-45,sub,13,col=grey)
        if note: centered(c,H/2-70,note,11,col=grey)
    return page(f)
# page plan
p={}; cur=3
p['2']=cur; cur+=1
p['2a']=cur; cur+=1; qm0=cur; cur+=n['qm']
p['2b']=cur; cur+=1; qc0=cur; cur+=n['qc']
p['2c']=cur; cur+=1
p['3']=cur; cur+=1; qa0=cur; cur+=n['qa']
total=cur-1
def title(c):
    centered(c,H-120,'University of Karachi',20,'Helvetica-Bold')
    centered(c,H-146,'Department of Computer Science (UBIT)',13,col=grey)
    c.setFillColor(ink); c.rect(80,H-175,W-160,3,fill=1,stroke=0)
    centered(c,H-260,'CSSE 604 Software Testing',28,'Helvetica-Bold')
    centered(c,H-300,'Final Portfolio',20)
    centered(c,H-330,'Quality Assurance, Quality Control and Research Work',12,col=grey)
    y=H-450
    for k,v in (('Candidate','Syed Sarim Jawad Zaidi'),('Seat number','B22110106080'),('Instructor','Sir Hussain Saleem'),('Email','zaidisarim9@gmail.com'),('Date','December 2026')):
        c.setFont('Helvetica',12); c.setFillColor(grey); c.drawRightString(W/2-10,y,k+':')
        c.setFont('Helvetica-Bold',12); c.setFillColor(ink); c.drawString(W/2+10,y,v); y-=28
    centered(c,60,'Repository: github.com/jawadsarim/Software-Testing',10,col=grey)
def toc(c):
    centered(c,H-90,'Table of Contents',22,'Helvetica-Bold')
    rows=[('1. Quality Control',p['2']),
      ('    1a. Numericals: Assignment 01, Chapter 10 problems',p['2a']),
      ('    1b. Simulation and QC report (with video)',p['2b']),
      ('    1c. Micro and macro datasets',p['2c']),
      ('2. Quality Assurance report',p['3'])]
    y=H-170
    for t,pg in rows:
        sub=t.startswith(' ')
        c.setFont('Helvetica' if sub else 'Helvetica-Bold',12 if sub else 13); c.setFillColor(ink)
        c.drawString(80,y,t.strip() if not sub else t); c.drawRightString(W-80,y,str(pg)); 
        c.setStrokeColor(HexColor('#cccccc')); c.line(80,y-6,W-80,y-6); y-=34
    centered(c,60,'Total pages: %d'%total,10,col=grey)
def place(c):
    centered(c,H/2+20,'Handwritten book questions',20,'Helvetica-Bold')
    centered(c,H/2-12,'Replace this page with the scanned handwritten pages.',12,col=grey)
def c2(c):
    centered(c,H-110,'1c. Micro and macro datasets',22,'Helvetica-Bold')
    L=['Both analyses are in the QC report (1b); this page shows where to find them.','',
     'Micro (small data): the 100 defects of the QA report',
     '  QC report Section 5, pages %d to %d of this portfolio'%(qc0+14,qc0+16),
     '  Pareto by count and by weighted risk, p chart, verification',
     '  Script: QC-Report/micro/qc_micro.m (Appendix C of the report)','',
     'Macro (big data): SECOM semiconductor data, 1,567 runs, 590 sensors',
     '  QC report Section 6, pages %d to %d of this portfolio'%(qc0+16,qc0+20),
     '  p chart, x-bar and R charts for two sensors, acceptance sampling, verification',
     '  Script: QC-Report/macro/qc_macro.m (Appendix D of the report)','',
     'Definitions of micro and macro as explained by Sir Hussain Saleem, 6 December 2026.']
    y=H-190
    for l in L:
        c.setFont('Helvetica-Bold' if l.startswith(('Micro','Macro')) else 'Helvetica',12); c.setFillColor(ink); c.drawString(80,y,l); y-=24
w=PdfWriter()
w.add_page(page(title)); w.add_page(page(toc))
w.add_page(divider('1. Quality Control','Chapter 10, Levin and Rubin: Statistics for Management'))
w.add_page(divider('1a. Numericals','Assignment 01: Quality Engineering and Business Statistics'))
for pg in PdfReader(QM).pages: w.add_page(pg)
w.add_page(divider('1b. Simulation and QC Report','Octave simulation, charts, micro and macro analysis','Simulation video submitted separately through the course form'))
for pg in PdfReader(QC).pages: w.add_page(pg)
w.add_page(page(c2))
w.add_page(divider('2. Quality Assurance Report','Hyundai Nishat Motors website: 100 tested defects'))
for pg in PdfReader(QA).pages: w.add_page(pg)
assert len(w.pages)==total,(len(w.pages),total)
w.add_metadata({'/Title':'CSSE 604 Final Portfolio - Syed Sarim Jawad Zaidi','/Author':'Syed Sarim Jawad Zaidi'})
w.compress_identical_objects()
w.write('/home/claude/out/B22110106080_Syed_Sarim_Jawad_Zaidi_Portfolio.pdf'); print(total,p,qc0)
