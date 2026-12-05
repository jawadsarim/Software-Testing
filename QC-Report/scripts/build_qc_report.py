"""Builds output/B22110106080_Syed_Sarim_Jawad_Zaidi_QC.docx (then run docx_to_pdf.py for the PDF)."""
import csv
from pathlib import Path
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

root = Path(__file__).resolve().parent.parent
B = root / "build"
ACCENT = RGBColor(0x1F, 0x3A, 0x5F)
NAME, SEAT = "Syed Sarim Jawad Zaidi", "B22110106080"
doc = Document()

# ---------- page and styles ----------
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(2.2); sec.top_margin = Cm(2.3); sec.bottom_margin = Cm(2.2)
st = doc.styles
st["Normal"].font.name = "Arial"; st["Normal"].font.size = Pt(10.5)
st["Normal"].element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
st["Normal"].paragraph_format.space_after = Pt(6); st["Normal"].paragraph_format.line_spacing = 1.2
for name, size, before in (("Heading 1", 16, 18), ("Heading 2", 13, 12), ("Heading 3", 11, 8)):
    s = st[name]; s.font.name = "Arial"; s.font.size = Pt(size); s.font.bold = True; s.font.color.rgb = ACCENT
    s.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial"); s.element.rPr.rFonts.set(qn("w:ascii"), "Arial"); s.element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")
    s.paragraph_format.space_before = Pt(before); s.paragraph_format.space_after = Pt(6); s.paragraph_format.keep_with_next = True

def fld(par, code, size=8):
    for kind, text in (("begin", None), (None, code), ("separate", None), (None, "1"), ("end", None)):
        r = par.add_run(); r.font.size = Pt(size); r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
        if kind:
            e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), kind); r._r.append(e)
        elif text == code:
            e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = code; r._r.append(e)
        else:
            r.text = text

def tabstop_right(par, cm):
    pPr = par._p.get_or_add_pPr(); tabs = OxmlElement("w:tabs"); t = OxmlElement("w:tab")
    t.set(qn("w:val"), "right"); t.set(qn("w:pos"), str(int(cm * 567))); tabs.append(t); pPr.append(tabs)

hp = sec.header.paragraphs[0]; tabstop_right(hp, 16.6)
r = hp.add_run("CSSE 604 Software Testing — Quality Control Report\t" + SEAT); r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
fp = sec.footer.paragraphs[0]; tabstop_right(fp, 16.6)
r = fp.add_run(NAME + "\tPage "); r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
fld(fp, "PAGE"); r = fp.add_run(" of "); r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x55, 0x55, 0x55); fld(fp, "NUMPAGES")

# ---------- helpers ----------
def P(text="", bold=False, italic=False, align=None, size=None, color=None, after=None, before=None, keep=False):
    p = doc.add_paragraph()
    if align: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    if before is not None: p.paragraph_format.space_before = Pt(before)
    if keep: p.paragraph_format.keep_with_next = True
    # **bold** inline markup
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part: continue
        r = p.add_run(part); r.bold = bold or (i % 2 == 1); r.italic = italic
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = color
    return p
def H(text, lvl=1): return doc.add_heading(text, lvl)
def bullets(items):
    for t in items:
        p = doc.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(2)
        for i, part in enumerate(t.split("**")):
            if part: rr = p.add_run(part); rr.bold = i % 2 == 1
def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), fill); tcPr.append(sh)
def table(headers, rows, widths, size=9, first_bold=False):
    t = doc.add_table(rows=1, cols=len(headers)); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]; c.width = Cm(widths[i]); shade(c, "1F3A5F"); c.text = ""
        r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = RGBColor(255, 255, 255)
    trPr = t.rows[0]._tr.get_or_add_trPr(); th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].width = Cm(widths[i]); cells[i].text = ""
            r = cells[i].paragraphs[0].add_run(str(v)); r.font.size = Pt(size); r.bold = first_bold and i == 0
            cells[i].paragraphs[0].paragraph_format.space_after = Pt(1)
            if ri % 2: shade(cells[i], "F3F6FA")
    for row in t.rows:
        trPr = row._tr.get_or_add_trPr(); cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); trPr.append(cs)
        for c in row.cells:
            for pp in c.paragraphs: pp.paragraph_format.keep_with_next = True
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t
def code(text):
    for line in text.strip("\n").split("\n"):
        p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.0
        r = p.add_run(line if line else " "); r.font.name = "Courier New"; r.font.size = Pt(7.5)
        r._r.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "Courier New")
n_fig = [0]
def fig(fn, caption, width=15.5):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.keep_with_next = True; p.paragraph_format.space_after = Pt(2)
    p.add_run().add_picture(str(B / fn), width=Cm(width)); n_fig[0] += 1
    c = P(f"Figure {n_fig[0]}. {caption}", italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=9, color=RGBColor(0x44, 0x44, 0x44), after=10)
def pagebreak(): doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
def formula(text):
    p = P(text, align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, after=6)
    for r in p.runs: r.font.name = "Cambria Math"

# ---------- title page ----------
P("Department of Computer Science (UBIT), University of Karachi", bold=True, size=14, color=ACCENT, align=WD_ALIGN_PARAGRAPH.CENTER, before=70)
P("CSSE 604 — Software Testing  |  Morning Program 2026", size=12, align=WD_ALIGN_PARAGRAPH.CENTER, after=40)
P("Quality Control Report", bold=True, size=28, color=ACCENT, align=WD_ALIGN_PARAGRAPH.CENTER, after=4)
P("Statistical Process Control, Acceptance Sampling and Simulation", size=15, align=WD_ALIGN_PARAGRAPH.CENTER, after=6)
P("Levin and Rubin, Statistics for Management, Chapter 10: Quality and Quality Control", size=11, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=60)
t = table(None if False else ["Detail", "Value"], [["Submitted by", NAME], ["Seat number", SEAT], ["Email ID", "zaidisarim9@gmail.com"],
      ["Contact number", "0333 3024614"], ["Submitted to", "Sir Hussain Saleem"], ["Simulation tool", "GNU Octave / MATLAB (script qc_simulation.m)"]], [5, 10], size=10.5, first_bold=True)
pagebreak()

# ---------- acknowledgement ----------
H("Acknowledgement")
P(f"I would like to express my sincere gratitude to my respected teacher, Sir Hussain Saleem, for his guidance, encouragement and practical knowledge throughout the CSSE 604 Software Testing course. His insistence that the numerical side of quality control be checked with a simulation tool, and not only worked by hand, shaped the way this report was prepared.")
P("I am also thankful to my class representatives and classmates for their support, and to the authors of the textbook, Richard I. Levin and David S. Rubin, whose Chapter 10 supplied the problems solved here.")
P(NAME, bold=True, before=24, after=0); P(SEAT)
pagebreak()
H("Table of Contents")
p = doc.add_paragraph()
for kind in ("begin", None, "separate", "txt", "end"):
    r = p.add_run()
    if kind == "txt":
        r.text = "Right-click and choose Update Field to build the table of contents."
    elif kind:
        e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), kind); r._r.append(e)
    else:
        e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = 'TOC \\o "1-2" \\h \\z \\u'; r._r.append(e)
pagebreak()

# ---------- 1 introduction ----------
H("1. Introduction")
P("Quality control (QC) checks that what a process actually produces meets the standard that was set for it. Quality assurance (QA) works earlier and more broadly: it designs the process and its checks so that defects are not made in the first place. My QA report applied that idea to a live website, finding 100 defects with 100 testing techniques. This QC report covers the other stream: it takes the statistical tools of Chapter 10 of Levin and Rubin (control charts, Pareto analysis and acceptance sampling) and applies them to the textbook's business cases.")
P("Every numerical problem was first solved by hand, in Assignment 01 (section 5). This report does the second step required by the course: the same problems are rebuilt in a simulation tool, the results are compared with the hand calculations, and the managerial meaning of each result is stated.")
H("1.1 Objectives", 2)
bullets(["Build x̄, R, p and c control charts and decide whether each process is in statistical control.",
         "Rank causes of defects with Pareto charts to find the vital few.",
         "Evaluate acceptance-sampling plans with OC curves, producer's risk, consumer's risk and AOQL.",
         "Verify every hand-calculated figure with an Octave/MATLAB script.",
         "Apply the tools to a micro dataset (my own 100 QA defects) and a macro dataset (1,567 semiconductor production runs), and check the theory with Monte Carlo experiments."])
H("1.2 Micro and macro datasets", 2)
table(["Level", "Data", "Where"], [
    ["Micro (small data)", "The 100 defects from my QA report on the Hyundai Nishat Motors website: Pareto analysis by count and by severity-weighted risk, and a p chart.", "Section 5"],
    ["Macro (big data)", "The SECOM semiconductor manufacturing data: 1,567 production runs with 590 sensor readings each. p chart, x̄ and R charts for two sensors, and acceptance sampling on real lots.", "Section 6"],
    ["Textbook numericals and Monte Carlo checks", "The Chapter 10 problems from Assignment 01, solved by script, plus random-number experiments on false alarms, run length and acceptance sampling.", "Sections 4 and 7"]],
    [4.2, 9.2, 2.6], first_bold=True)
P("Micro means small data and macro means big data, as explained by Sir Hussain Saleem in his voice message of 6 December 2026.", italic=True, size=9)

# ---------- 2 method ----------
H("2. Method and Tools")
H("2.1 Workflow", 2)
P("The work followed the loop in Figure 1: collect the data, compute by hand, compute again by script, compare, and only then interpret.")
fig("qc-workflow.png", "QC workflow: hand calculation and simulation are compared before any result is accepted.", 13.5)
H("2.2 Tools", 2)
table(["Tool", "Use"], [
    ["GNU Octave 9 (MATLAB compatible)", "qc_simulation.m: control limits, charts, risks, OC curve, Monte Carlo. Runs unchanged in MATLAB."],
    ["Python 3 with matplotlib", "Report-quality versions of the charts, drawn from the same data."],
    ["Mermaid", "Workflow diagram."],
    ["Chapter 10 factor table (Appendix Table 9)", "d₂, A₂, d₃, D₃ and D₄ for n = 5, 6 and 10."]], [5.5, 10.5], first_bold=True)
H("2.3 Formulas", 2)
formula("x̄ chart:  CL = x̿ = Σx̄ / k;   UCL, LCL = x̿ ± A₂R̄   (A₂ = 3 / (d₂√n))")
formula("R chart:  CL = R̄;   UCL = D₄R̄;   LCL = D₃R̄")
formula("p chart:  CL = p̄;   UCL, LCL = p̄ ± 3√(p̄q̄ / n)   (negative LCL set to 0)")
formula("c chart:  CL = c̄;   UCL, LCL = c̄ ± 3√c̄")
formula("Acceptance sampling:  P(accept) = Σ (r = 0 to c) C(n, r) pʳ (1 − p)ⁿ⁻ʳ")
formula("Producer's risk = 1 − P(accept | AQL);   Consumer's risk = P(accept | LTPD);   AOQ = p · P(accept) · (N − n) / N")
H("2.4 How to run the simulation", 2)
P("Open MATLAB or Octave in the folder QC-Report/simulation and type qc_simulation. The script prints every result in the command window, saves the charts in the figures folder and writes simulation_results.csv. The random-number generator is seeded (rng(604)), so the Monte Carlo results can be repeated.")

# ---------- 3 factors ----------
H("3. Data and Control-Chart Factors")
table(["n", "d₂", "A₂", "d₃", "D₃", "D₄"], [["5", "2.326", "0.577", "0.864", "0", "2.114"], ["6", "2.534", "0.483", "0.848", "0", "2.004"], ["10", "3.078", "0.308", "0.797", "0.223", "1.777"]],
      [2, 2.6, 2.6, 2.6, 2.6, 2.6], size=10)
P("Sample size n = 6 is used for the TransCarolina problem and n = 10 for Global Bank.")

# ---------- 4 results ----------
H("4. Simulation Results")
H("4.1 Worked example: TransCarolina express teller (x̄ and R charts)", 2)
P("**Case.** Six transactions are timed each business day for 20 days (n = 6, k = 20). The bank's goal is an average under 60 seconds.")
P("**Result.** The script returns x̿ = 63.0 s and R̄ = 11.85 s, giving x̄ limits of 57.3 and 68.7 s and an R-chart UCL of 23.7 s (LCL = 0). Every Friday mean (69.7, 70.0, 70.8 and 69.8 s) lies above the UCL, so the mean is out of control. All ranges are inside the limits, but the four largest ranges (17 to 19 s) also fall on Fridays.")
fig("5_1a.png", "TransCarolina, all 20 days. Circled points are Fridays, all above the UCL.")
P("**Assignable cause.** A trainee staffs the line on Fridays. With the 4 Fridays removed (k = 16), the script gives x̿ = 61.2 s, R̄ = 10.3 s, x̄ limits 56.3 to 66.2 s and an R-chart UCL of 20.7 s. All 16 means and ranges are now inside the limits.")
fig("5_1a_rev.png", "TransCarolina after removing the Friday samples: the process is in control.")
P("**Managerial meaning.** In control is not the same as meeting the goal. The experienced teller's process is stable but averages 61.2 s, above the 60 s target. Reaching the goal needs a change to the process itself, which is a QA action, not more charting.")

H("4.2 Global Bank check encoding (x̄ and R charts)", 2)
P("**Case.** Checks encoded in 2-minute periods; n = 10 per hour for 16 hours over two shifts.")
P("**Result.** x̿ = 50.00 and R̄ = 6.75, so the x̄ limits are 47.92 and 52.08 and the R limits are 1.51 and 11.99. No point is outside the limits. However, shift 1 averages 49.16 (seven of eight points below the centre line) and shift 2 averages 50.84 (all eight at or above it). The mean is therefore not fully in control; this run of points on one side of the centre line is a pattern signal even though no single point breaks a limit.")
fig("5_1b.png", "Global Bank: no point beyond the limits, but a clear step between shift 1 and shift 2.")
P("**Managerial meaning.** Investigate what differs between shifts (staffing, fatigue, equipment, batch mix) before it grows into an out-of-limit problem. Variability is in control.")

H("4.3 R&H Bloch tax-return audits (p chart)", 2)
P("**Case.** Target: no more than 2% of returns audited. 125 returns sampled each week for 16 weeks (2,000 returns, 45 audited).")
P("**Result.** p̄ = 0.0225. Hypothesis test (H₀: p = 0.02, α = 0.05): z = 0.80, below the critical 1.645, so the firm meets its goal overall. The p chart with p = 0.02 and n = 125 has UCL = 0.0576 and LCL = 0; all 16 weeks are below the UCL. The audit rate nevertheless rises from 0.024 in mid-March to 0.048 in the week ending 15 April, then falls back.")
fig("5_2a.png", "R&H Bloch p chart: within limits, but a non-random rise before the 15 April deadline.")
P("**Managerial meaning.** The annual average passes, but returns prepared in the deadline rush are audited more often. Deadline-season quality is the weak point.")

H("4.4 Photomatic print defects (p chart and c chart)", 2)
P("**Case.** Specification: at most 1 defect per 1,000 prints. 2,000 prints sampled from each of 20 runs; 40 defectives in total.")
P("**Result.** p̄ = 0.0010, exactly the specification. The p-chart UCL is 0.00312 (LCL = 0) and the largest run is 0.0020, so the process is in control. Treating each run as one inspection unit, the c chart has c̄ = 2.0, UCL = 6.24 and LCL = 0; counts range from 0 to 4. The two charts agree because n is constant and p is very small, so the Poisson distribution (λ = np = 2.0) approximates the binomial well.")
fig("5_2b.png", "Photomatic p chart: all runs below the UCL of 0.00312.")
fig("5_3.png", "Photomatic c chart: all counts below the UCL of 6.24.")

H("4.5 Pareto analysis of condo punch lists", 2)
P("**Case.** 825 problems across 500 condos, grouped by subcontractor.")
P("**Result.** Wallboard (303, 36.7%) and electrical (257, 31.2%) together account for 67.9% of all problems. These are the dragons to slay first; once they are fixed, tile becomes the next priority (continuous quality improvement).")
fig("5_4a.png", "Pareto chart: two of nine named subcontractors cause 67.9% of problems.")
table(["Rank", "Subcontractor", "Problems", "% of total", "Cumulative %"], [
    ["1", "Wallboard", "303", "36.7", "36.7"], ["2", "Electrical", "257", "31.2", "67.9"], ["3", "Tile", "51", "6.2", "74.1"], ["4", "Heating/AC", "35", "4.2", "78.3"],
    ["5", "Roofing", "31", "3.8", "82.1"], ["6", "Flooring", "23", "2.8", "84.8"], ["7", "Plumbing", "22", "2.7", "87.5"], ["8", "Painting", "19", "2.3", "89.8"],
    ["9", "Windows", "16", "1.9", "91.8"], ["10", "Other", "68", "8.2", "100.0"]], [1.6, 4.4, 2.6, 2.6, 3.2], size=9)
P("The News and Reporter (Exercise 10-31) follows the same logic at two levels: the Classified department causes 104 of 167 problems (62.3%), and within Classified, incorrect special instructions cause 37 of 104 (35.6%). The first fix is how the desk captures and passes on special instructions.")

H("4.6 Acceptance sampling and the OC curve", 2)
P("**Northway Computers (n = 100, c = 1; AQL 1%, LTPD 2%).** The script returns producer's risk 0.2642 (a good lot is rejected about one time in four) and consumer's risk 0.4033 (a bad lot is accepted about two times in five). With c = 0 the consumer's risk falls to 0.1326 but the producer's risk rises to 0.6340.")
fig("5_5c.png", "OC curve for n = 100, c = 1, with the AQL and LTPD points marked.")
P("**Average outgoing quality.** With N = 1,000 and rejected lots fully inspected, the maximum AOQ (the AOQL) is 0.75% at p = 1.6%. In the long run no more than about 7.5 defective drives are shipped per 1,000.")
fig("5_5c_aoq.png", "AOQ curve: AOQL of about 0.75% at an incoming defect rate of 1.6%.")
P("**Comparing four plans (N = 2,500; AQL 1%, LTPD 1.5%).**")
table(["Plan", "P(accept) at AQL", "Producer's risk", "P(accept) at LTPD (consumer's risk)"], [
    ["n = 200, c = 1", "0.4046", "0.5954", "0.1969"], ["n = 200, c = 2", "0.6767", "0.3233", "0.4215"],
    ["n = 250, c = 1", "0.2858", "0.7142", "0.1099"], ["n = 250, c = 2", "0.5432", "0.4568", "0.2749"]], [3.6, 3.8, 3.8, 5.0], size=9.5)
P("Raising c protects the producer but exposes the consumer; raising n at a fixed c protects the consumer but hurts the producer. Because the AQL (1%) and LTPD (1.5%) are so close, no plan of this size keeps both risks low. The buyer must accept a wider AQL–LTPD gap or pay for much larger samples.")

H("4.7 Monte Carlo experiments", 2)
rows = list(csv.DictReader(open(root / "simulation" / "simulation_results.csv")))
fa = [r for r in rows if r["test"] == "false_alarm"][0]
P(f"**False alarms.** 100,000 samples of n = 6 were drawn from a process that really is in control, with σ estimated as R̄/d₂ (= {11.85/2.534:.2f} s). The share falling outside the x̄ limits was {float(fa['simulated']):.4f}, against the theoretical 0.0027 for 3-sigma limits. A chart therefore raises a false alarm about once in 370 samples.")
P("**Detecting a shift.** The average run length (ARL) is the number of samples until the first signal. Starting from the TransCarolina limits, the mean was shifted by 0 to 2 process standard deviations and 4,000 runs were simulated for each shift.")
table(["Mean shift (σ)", "Simulated ARL", "Theoretical ARL"], [[r["shift_or_p"], f"{float(r['simulated']):.1f}", f"{float(r['reference']):.1f}"] for r in rows if r["test"] == "ARL"], [4, 4, 4], size=10)
fig("macro_arl.png", "A shift of 1σ is caught in about 3 samples; a shift of 0.5σ takes about 26.")
P("A shift of half a standard deviation takes about 26 samples to show, which is why the Global Bank pattern rules (runs on one side of the centre line) matter: they catch small shifts the limits alone are slow to find.")
P("**Random-sampling check of the OC curve.** 200,000 random samples of n = 100 were drawn for each incoming defect rate and accepted when at most 1 defective was found.")
table(["Incoming defect rate", "Simulated P(accept)", "Exact P(accept)"], [[f"{float(r['shift_or_p'])*100:.0f}%", r["simulated"], r["reference"]] for r in rows if r["test"] == "acceptance"], [4.5, 4.5, 4.5], size=10)

# ---------- 5 micro ----------
H("5. Micro Dataset: the 100 Defects of the QA Report")
H("5.1 Data", 2)
P("The micro dataset is the defect log of my QA report on the Hyundai Nishat Motors website: 100 defects, BUG-001 to BUG-100, in the order they were found. Each defect belongs to one of six site areas and has a severity (3 High, 37 Medium, 60 Low, no Critical). For the risk ranking, severity is turned into a weight: Critical 4, High 3, Medium 2, Low 1. The script qc_micro.m reads the log from micro_defects.csv.")
H("5.2 Pareto analysis: count against severity-weighted risk", 2)
P("**Result.** By count, content and pages (45) and forms and booking flows (36) hold 81 of the 100 defects. By weighted risk (total 143) the same two areas hold 113 points, 79%. Below the top two the order changes: performance (risk 7, three defects including one High) moves above site search (risk 5, four defects, all Low or Medium), because a single High defect weighs as much as three Low ones.")
fig("micro_pareto.png", "Micro dataset: the same two areas lead by count and by weighted risk, but the order of the minor areas changes.", 16)
table(["Area", "Defects", "High", "Medium", "Low", "Weighted risk"], [
    ["Content and pages", "45", "0", "15", "30", "60"], ["Forms and booking flows", "36", "1", "15", "20", "53"],
    ["Navigation", "9", "1", "3", "5", "14"], ["Performance", "3", "1", "2", "0", "7"],
    ["Site search", "4", "0", "1", "3", "5"], ["Security headers and transport", "3", "0", "1", "2", "4"],
    ["Total", "100", "3", "37", "60", "143"]], [5.6, 2, 1.7, 2, 1.7, 3], size=9)
P("**Managerial meaning.** Fix the two vital areas first, but do not ignore the three High defects, which sit in navigation, performance and forms. A count-only ranking would hide the performance problem.")
H("5.3 p chart: severity mix over the testing sequence", 2)
P("**Case.** The 100 defects were cut into 10 consecutive samples of n = 10. For each sample the script counts the Medium and High defects. The centre line is p̄ = 40/100 = 0.40, so the limits are 0.40 ± 3√(0.40 × 0.60 / 10) = 0.40 ± 0.465, giving UCL = 0.8648 and LCL = 0 (a negative limit is set to 0).")
P("**Result.** The ten sample values are 0.5, 0.2, 0.7, 0.5, 0.6, 0.5, 0.3, 0.3, 0.4 and 0.0. No point is outside the limits and the longest run on one side of the centre line is 4. The chart therefore shows a stable severity mix. The last sample (BUG-091 to BUG-100) has no Medium or High defect because those defects were all minor content and wording issues found in the final sweep.")
fig("micro_p.png", "Micro dataset: p chart of the share of Medium and High defects per 10 defects.")
P("**Monte Carlo check.** If the true Medium-or-High rate were a constant 0.40, 20,000 simulated logs give a highest sample value of 0.7 or more with probability 0.43. The 0.7 in the third sample is therefore ordinary variation, not a signal.")
P("**Caution.** A defect log in discovery order is not a production line: the order reflects the testing plan, and the sample of 10 is small, so the limits are wide. The chart is shown to illustrate the tool, not to claim that the testing process was in control.", italic=True, size=9.5)
H("5.4 Verification", 2)
table(["Quantity", "By hand from the QA log", "Octave script", "Match"], [
    ["Defects in top two areas", "45 + 36 = 81 (81%)", "81 (81.0%)", "Yes"],
    ["Weighted risk by area", "60, 53, 14, 7, 5, 4 (total 143)", "60, 53, 14, 7, 5, 4 (143)", "Yes"],
    ["Share of risk in top two", "113 / 143 = 79.0%", "79.0%", "Yes"],
    ["p̄ and UCL", "0.400; 0.8648", "0.400; 0.8648", "Yes"],
    ["Samples outside limits", "0", "0", "Yes"]], [4.4, 4.6, 4.2, 2.8], size=9)

# ---------- 6 macro ----------
H("6. Macro Dataset: SECOM Semiconductor Production Runs")
H("6.1 Data", 2)
P("SECOM is a public dataset of a semiconductor manufacturing process, donated by Michael McCann and Adrian Johnston to the UCI Machine Learning Repository in 2008. It holds 1,567 production runs. Each run has 590 sensor readings (some missing) and a time stamp, and is labelled pass (−1) or fail (+1). The runs span 19 July to 17 October 2008, and 104 of them (6.64%) failed. The sensors are anonymous, so a signal can be located in time but cannot be traced to a named machine. All runs were sorted by time before charting.")
H("6.2 p chart: failing runs per 50 runs", 2)
P("**Result.** The runs form 31 consecutive samples of n = 50 (the last 17 runs are left out). The centre line is p̄ = 0.0671 and the limits are 0.0671 ± 3√(0.0671 × 0.9329 / 50), so UCL = 0.1732 and LCL = 0. Four samples exceed the UCL: sample 1 (19 to 29 July, 10 failures, p = 0.20), sample 4 (7 to 12 August, 10 failures), sample 5 (13 to 18 August, 10 failures) and sample 27 (4 to 6 October, 9 failures, p = 0.18). The longest run on one side of the centre line is 9 samples, the low-failure stretch from late August to September.")
fig("macro_p.png", "SECOM p chart: four samples (circled) are above the upper limit.")
P("**Managerial meaning.** The process is not in statistical control. Failures were concentrated at the start of the record: the first four lots of 100 runs fail at 17%, 12%, 15% and 10%, while most later lots fail at 2% to 6%. Three of the four out-of-control samples fall between 19 July and 18 August, so something improved after mid-August. The 4 to 6 October signal is a separate event to investigate. Because the centre line includes the signal samples, the limits should be recomputed after the causes are found.")
H("6.3 x̄ and R charts for two sensors", 2)
P("From the sensors with fewer than 5% missing values, the two most related to failure were chosen by the absolute correlation between the reading and the fail label: sensor 60 (0.156) and sensor 104 (0.151). Both correlations are weak, so no single sensor explains the failures. Each sensor's readings were grouped into 313 subgroups of 5 consecutive runs (missing values replaced by the sensor mean). The first 60 subgroups, which are the first 300 runs up to 19 August 2008, set the limits (Phase I), and the remaining 253 subgroups are monitored against them (Phase II). The factors for n = 5 are A₂ = 0.577, D₃ = 0 and D₄ = 2.114.")
table(["Sensor", "x̿ (CL)", "x̄ limits", "R̄", "R UCL", "Phase II: x̄ outside", "Phase II: R above UCL"], [
    ["60", "11.647", "−3.815 to 27.110", "26.799", "56.652", "2 of 253", "1 of 253"],
    ["104", "−0.006", "−0.009 to −0.004", "0.004", "0.008", "234 of 253", "27 of 253"]], [1.5, 1.8, 3.2, 1.8, 1.8, 3.0, 3.0], size=8.5)
fig("macro_sensor2.png", "Sensor 104: the mean falls below the limits soon after the first 60 subgroups and stays there.", 15)
P("**Sensor 104.** The subgroup mean falls from an average of −0.0063 in the first 300 runs to −0.0106 afterwards. 234 of the 253 monitored means are outside the limits, a sustained shift and not an isolated point, and the range signals 27 times. Something changed in the process or in the sensor after the first 300 runs (a recalibration, a different material or equipment, for example). The data cannot say which, so this is an assignable-cause search for the engineers.")
fig("macro_sensor1.png", "Sensor 60: the mean and the range both settle to a lower level after the first 60 subgroups.", 15)
P("**Sensor 60.** Only 2 means and 1 range break the limits, but the picture still matters: after Phase I both the mean and the variation fall to a much lower level, so the Phase I limits are now far too wide and would miss a real shift of ordinary size. Limits must be recomputed once a process changes.")
H("6.4 Acceptance sampling on real lots", 2)
P("The 1,567 runs were cut into 15 lots of 100 consecutive runs, and a sampling plan of n = 20, c = 1 was applied (accept the lot if at most one failure is found in the 20 runs inspected). The lot defect rates run from 2% to 17% with a mean of 6.9%. The exact probability of acceptance is 0.9401 at a 2% defect rate, 0.5965 at the 6.9% mean and 0.3917 at 10%. Five lots (1 to 4 and 14) have a defect rate of 10% or more, where the plan accepts at most 39% of the time, so it would reject most of the early lots, which is what a buyer wants.")
fig("macro_lots.png", "SECOM lots: failing runs per lot (left) and where the 15 lots fall on the OC curve (right).", 16)
P("**Monte Carlo check.** Drawing 20 runs at random from a randomly chosen real lot 20,000 times, the plan accepted 0.6340 of the time. The average of the exact lot-by-lot binomial probabilities is 0.6371. The small difference is expected: the simulation samples without replacement from lots of 100, and a simulation has random error of about 0.003 at this size.")
H("6.5 Verification", 2)
table(["Quantity", "Octave script", "Independent Python check", "Match"], [
    ["Runs and failures", "1,567; 104", "1,567; 104", "Yes"],
    ["p̄ and UCL (n = 50)", "0.0671; 0.1732", "0.0671; 0.1732", "Yes"],
    ["Samples above UCL", "1, 4, 5, 27", "1, 4, 5, 27", "Yes"],
    ["Sensor 60 limits and signals", "CL 11.647, UCL 27.110, LCL −3.815; 2 and 1", "same", "Yes"],
    ["Sensor 104 limits and signals", "CL −0.006, UCL −0.004, LCL −0.009; 234 and 27", "same", "Yes"],
    ["P(accept) at 2%, mean, 10%", "0.9401; 0.5965; 0.3917", "0.9401; 0.5965; 0.3917", "Yes"],
    ["Mean lot-by-lot P(accept)", "0.6371", "0.6371", "Yes"]], [4.4, 5.2, 4.0, 1.6], size=8.5)
P("The second tool is the Python script qc_macro_check.py in the scripts folder, written independently of the Octave script.")

# ---------- 7 verification ----------
H("7. Verification of the Textbook Numericals: Hand Calculation against Simulation")
table(["Quantity", "By hand (Assignment 01)", "Octave script", "Match"], [
    ["5.1a x̿ and R̄", "63.0 s; 11.85 s", "63.0 s; 11.85 s", "Yes"],
    ["5.1a x̄ limits", "57.3 to 68.7", "57.3 to 68.7", "Yes"],
    ["5.1a R-chart UCL", "23.7", "23.7", "Yes"],
    ["5.1a Friday means above UCL", "4 of 4", "4 of 4", "Yes"],
    ["5.1a revised x̄ limits (k = 16)", "56.2 to 66.2", "56.3 to 66.2", "Rounding (hand used 61.2 − 5.0)"],
    ["5.1a revised R UCL", "20.6", "20.7", "Rounding (hand used R̄ = 10.3)"],
    ["5.1b x̿ and R̄", "50.0; 6.75", "50.00; 6.75", "Yes"],
    ["5.1b x̄ limits", "47.92 to 52.08", "47.92 to 52.08", "Yes"],
    ["5.1b R limits", "1.51 to 11.99", "1.51 to 11.99", "Yes"],
    ["5.1b shift means", "49.16; 50.84", "49.16; 50.84", "Yes"],
    ["5.2a p̄ and z", "0.0225; 0.80", "0.0225; 0.80", "Yes"],
    ["5.2a p-chart UCL", "0.0576", "0.0576", "Yes"],
    ["5.2b p-chart UCL", "0.00312", "0.00312", "Yes"],
    ["5.3 c̄ and UCL", "2.0; 6.24", "2.0; 6.24", "Yes"],
    ["5.4a cumulative % of top two", "67.9%", "67.9%", "Yes"],
    ["5.5a producer's risk (n = 100, c = 1)", "0.2643", "0.2642", "Rounding"],
    ["5.5a consumer's risk", "0.4033", "0.4033", "Yes"],
    ["5.5a c = 0 risks", "0.1326; 0.6340", "0.1326; 0.6340", "Yes"],
    ["5.5b n = 200, c = 1", "0.5954; 0.1969", "0.5954; 0.1969", "Yes"],
    ["5.5b n = 200, c = 2", "0.3233; 0.4215", "0.3233; 0.4215", "Yes"],
    ["5.5b n = 250, c = 1", "0.7143; 0.1099", "0.7142; 0.1099", "Rounding"],
    ["5.5b n = 250, c = 2", "0.4568; 0.2749", "0.4568; 0.2749", "Yes"],
    ["5.5c OC curve (11 points)", "1.0000 to 0.0003", "identical", "Yes"],
    ["5.5c AOQL", "0.75% at p ≈ 1.6%", "0.75% at p = 1.6%", "Yes"]], [5.4, 3.9, 3.6, 3.3], size=8.5)
P("All 24 checked quantities agree. Four differ only in the last printed digit because the hand calculation used rounded intermediate values (for example 0.7357 instead of 0.73575). The conclusions are unaffected.")

# ---------- 6 conclusion ----------
H("8. Conclusions")
bullets(["**TransCarolina:** out of control every Friday; fixing the trainee-staffing cause gives a stable process at 61.2 s, still above the 60 s goal, so the process must be redesigned.",
         "**Global Bank:** within limits, but a step change between shifts needs investigation before it becomes a defect problem.",
         "**R&H Bloch and Photomatic:** in control and meeting target; Bloch shows a deadline-season pattern worth managing.",
         "**Condo punch lists:** two subcontractors cause 67.9% of problems and get supervision first.",
         "**Acceptance sampling:** with AQL and LTPD close together, no small plan keeps both risks low.",
         "**Micro dataset (my 100 QA defects):** two areas hold 81% of defects and 79% of the severity-weighted risk; the mix of Medium and High defects is stable (no point outside the p chart limits).",
         "**Macro dataset (SECOM):** 104 of 1,567 runs failed (6.64%); four samples of 50 runs exceed the p chart limit, three of them in July and August 2008, and one sensor shows a sustained downward shift after the first 300 runs.",
         "**Simulation:** the Octave script reproduces every hand result, and the Monte Carlo experiments confirm the theory (false-alarm rate 0.0026 against 0.0027; acceptance probabilities within 0.0003)."])
H("9. Link to the QA Report")
P("Section 5 applies the QC tools to the QA work I submitted: the 100 defects found on the Hyundai Nishat Motors website are ranked in Pareto charts and monitored with a p chart. QC measures what the process produced; QA changes the process so the numbers improve. The Pareto result gives the QA team a short list: forms and booking flows, and content and pages, hold 81% of the defects.")

H("10. References")
bullets(["Levin, R. I. and Rubin, D. S. Statistics for Management, Chapter 10, Quality and Quality Control, pp. 465–515.",
         "Assignment 01, Quality Engineering and Business Statistics: Project Report and Study Guide, section 5 (hand calculations).",
         "GNU Octave documentation, https://octave.org/doc/",
         "McCann, M. and Johnston, A., SECOM Data Set (data from a semiconductor manufacturing process, donated 19 November 2008), UCI Machine Learning Repository.",
         "Project repository and QA defect log: https://github.com/jawadsarim/Software-Testing"])

# ---------- appendix ----------
pagebreak()
H("Appendix A: Simulation Script (qc_simulation.m)")
code((root / "simulation" / "qc_simulation.m").read_text(encoding="utf-8"))
pagebreak()
H("Appendix B: Script Output")
code((root / "simulation" / "simulation_output.txt").read_text(encoding="utf-8"))

pagebreak()
H("Appendix C: Micro Dataset Script (qc_micro.m) and Output")
code((root / "micro" / "qc_micro.m").read_text(encoding="utf-8"))
P("Output:", bold=True, before=8)
code((root / "micro" / "micro_output.txt").read_text(encoding="utf-8"))
pagebreak()
H("Appendix D: Macro Dataset Script (qc_macro.m) and Output")
code((root / "macro" / "qc_macro.m").read_text(encoding="utf-8"))
P("Output:", bold=True, before=8)
code((root / "macro" / "macro_output.txt").read_text(encoding="utf-8"))

out = root / "output"; out.mkdir(exist_ok=True)
fn = out / f"{SEAT}_Syed_Sarim_Jawad_Zaidi_QC.docx"
doc.save(fn); print(fn)
