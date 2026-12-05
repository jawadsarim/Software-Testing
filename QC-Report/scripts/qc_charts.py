"""Draws the QC report charts (matplotlib) from the Chapter 10 data used in qc_simulation.m."""
import csv, math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker

root = Path(__file__).resolve().parent.parent
out = root / "build"; out.mkdir(exist_ok=True)
BLUE, RED, GREEN, GREY = "#1F3A5F", "#B42318", "#2E7D32", "#6b7280"

def style(ax, title, xl="", yl=""):
    ax.set_title(title, fontsize=11, fontweight="bold", loc="left")
    ax.set_xlabel(xl); ax.set_ylabel(yl)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.grid(True, color="#e5e5e5"); ax.set_axisbelow(True)

def line(ax, x, y, hi=None):
    ax.plot(x, y, "-o", color=BLUE, ms=4, lw=1.4)
    if hi is not None and len(hi):
        ax.plot(np.array(x)[hi], np.array(y)[hi], "o", ms=10, mfc="none", mec=RED, mew=1.8)

def limits(ax, k, cl, ucl, lcl):
    ax.hlines(cl, 0.5, k + 0.5, color=GREEN, lw=1.4); ax.hlines(ucl, 0.5, k + 0.5, color=RED, ls="--", lw=1.3)
    if lcl is not None: ax.hlines(lcl, 0.5, k + 0.5, color=RED, ls="--", lw=1.3)
    ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    xr = k + 0.7
    ax.text(xr, cl, f"CL {cl:.2f}", va="center", fontsize=8, color=GREEN)
    ax.text(xr, ucl, f"UCL {ucl:.2f}", va="center", fontsize=8, color=RED)
    if lcl is not None: ax.text(xr, lcl, f"LCL {lcl:.2f}", va="center", fontsize=8, color=RED)
    ax.set_xlim(0.5, k + 3.2)

def xr_chart(data, f, name, fn, hi=None, xl="Sample"):
    d2, A2, D3, D4 = f
    X = np.array(data, float); xb = X.mean(1); R = X.max(1) - X.min(1)
    cl, rb = xb.mean(), R.mean(); k = len(xb); x = np.arange(1, k + 1)
    fig, (a, b) = plt.subplots(2, 1, figsize=(7.2, 5.6), dpi=200, sharex=True)
    line(a, x, xb, hi); limits(a, k, cl, cl + A2 * rb, cl - A2 * rb); style(a, f"{name}: x̄ chart", "", "Sample mean")
    line(b, x, R, None); limits(b, k, rb, D4 * rb, D3 * rb if D3 else None); style(b, "R chart", xl, "Range")
    fig.tight_layout(); fig.savefig(out / fn); plt.close(fig)

def xr_summary(xb, R, f, name, fn):
    A2, D3, D4 = f; cl, rb = np.mean(xb), np.mean(R); k = len(xb); x = np.arange(1, k + 1)
    fig, (a, b) = plt.subplots(2, 1, figsize=(7.2, 5.6), dpi=200, sharex=True)
    line(a, x, xb); limits(a, k, cl, cl + A2 * rb, cl - A2 * rb); style(a, f"{name}: x̄ chart", "", "Hourly mean")
    a.axvspan(8.5, 16.5, color="#fde68a", alpha=.35); a.text(12.5, a.get_ylim()[0] + 0.05, "Shift 2", ha="center", va="bottom", fontsize=8)
    line(b, x, R); limits(b, k, rb, D4 * rb, D3 * rb); style(b, "R chart", "Hour (0700 to 2200)", "Range")
    fig.tight_layout(); fig.savefig(out / fn); plt.close(fig)

def p_chart(p, cl, ucl, name, fn, yl="Fraction", xl="Sample"):
    k = len(p); x = np.arange(1, k + 1)
    fig, ax = plt.subplots(figsize=(7.2, 3.3), dpi=200)
    line(ax, x, p); limits(ax, k, cl, ucl, None); style(ax, name, xl, yl)
    ax.set_ylim(0, max(max(p), ucl) * 1.15)
    fig.tight_layout(); fig.savefig(out / fn); plt.close(fig)

# --- 5.1a TransCarolina
T = [[63,55,56,53,61,64],[60,63,60,65,61,66],[57,60,61,65,66,62],[58,64,60,61,57,65],[79,68,65,61,74,71],
     [55,66,62,63,56,52],[57,61,58,64,55,63],[58,51,61,57,66,59],[65,66,62,68,61,67],[73,66,61,70,72,78],
     [57,63,56,64,62,59],[66,63,65,59,70,61],[63,53,69,60,61,58],[68,67,59,58,65,59],[70,62,66,80,71,76],
     [65,59,60,61,62,65],[63,69,58,56,66,61],[61,56,62,59,57,55],[65,57,69,62,58,72],[70,60,67,79,75,68]]
F6 = (2.534, 0.483, 0, 2.004)
xr_chart(T, F6, "TransCarolina teller line, all 20 days", "5_1a.png", hi=[4, 9, 14, 19], xl="Business day")
xr_chart([r for i, r in enumerate(T) if i not in (4, 9, 14, 19)], F6, "TransCarolina, Fridays removed (k = 16)", "5_1a_rev.png", xl="Business day (Fridays excluded)")
# --- 5.1b Global Bank
xbG = [49.4,49.9,48.8,50.1,49.7,48.1,48.6,48.7,50.7,51.3,51.1,51.6,50.0,50.5,51.4,50.1]
RG = [4,7,7,4,7,10,7,10,6,4,9,9,6,7,4,7]
xr_summary(xbG, RG, (0.308, 0.223, 1.777), "Global Bank check encoding", "5_1b.png")
# --- 5.2a Bloch
aud = np.array([2,1,2,3,5,4,5,6,3,1,1,3,2,2,3,2]) / 125
p_chart(aud, 0.02, 0.02 + 3 * math.sqrt(.02 * .98 / 125), "R&H Bloch: audited fraction (p chart, n = 125)", "5_2a.png", "Fraction audited", "Week (1 = 25 Feb)")
# --- 5.2b / 5.3 Photomatic
d = np.array([3,1,2,4,4,2,2,3,1,0,2,2,1,3,2,2,0,4,2,0])
p_chart(d / 2000, 0.001, 0.001 + 3 * math.sqrt(.001 * .999 / 2000), "Photomatic: fraction defective (p chart, n = 2,000)", "5_2b.png", "Fraction defective", "Run")
k = len(d); fig, ax = plt.subplots(figsize=(7.2, 3.3), dpi=200); line(ax, np.arange(1, k + 1), d)
limits(ax, k, 2.0, 2 + 3 * math.sqrt(2), None); style(ax, "Photomatic: defects per run (c chart)", "Run", "Defects c"); ax.set_ylim(0, 7)
fig.tight_layout(); fig.savefig(out / "5_3.png"); plt.close(fig)
# --- 5.4a Pareto
cat = ["Wallboard","Electrical","Tile","Heating/AC","Roofing","Flooring","Plumbing","Painting","Windows","Other"]
cnt = np.array([303,257,51,35,31,23,22,19,16,68]); cum = 100 * cnt.cumsum() / cnt.sum()
fig, ax = plt.subplots(figsize=(7.2, 3.9), dpi=200); ax.bar(cat, cnt, color=[RED, RED] + [BLUE] * 8, width=.65)
ax.set_ylabel("Problems"); ax.tick_params(axis="x", rotation=35); style(ax, "Pareto chart: condo punch-list problems (N = 825)", "", "Problems")
a2 = ax.twinx(); a2.plot(cat, cum, "-o", color="#111", ms=4); a2.set_ylim(0, 105); a2.set_ylabel("Cumulative %")
a2.axhline(80, color=GREY, ls=":"); a2.spines["top"].set_visible(False)
for i in (0, 1): a2.annotate(f"{cum[i]:.1f}%", (i, cum[i]), xytext=(6, -12), textcoords="offset points", fontsize=8)
fig.tight_layout(); fig.savefig(out / "5_4a.png"); plt.close(fig)
# --- 5.5c OC curve and AOQ
def pa(n, c, p): return sum(math.comb(n, r) * p**r * (1 - p)**(n - r) for r in range(c + 1))
pp = np.arange(0, .1001, .0005); Pa = np.array([pa(100, 1, p) for p in pp])
fig, ax = plt.subplots(figsize=(7.2, 3.8), dpi=200); ax.plot(100 * pp, Pa, color=BLUE, lw=2)
ax.axvline(1, color=GREEN, ls="--"); ax.axvline(2, color=RED, ls="--")
ax.plot([1], [pa(100,1,.01)], "o", color=GREEN); ax.plot([2], [pa(100,1,.02)], "o", color=RED)
ax.annotate("AQL 1%: P(accept) 0.736\nproducer's risk 0.264", (1, .736), xytext=(2.6, .85), fontsize=8, arrowprops=dict(arrowstyle="-", color=GREEN))
ax.annotate("LTPD 2%: P(accept) 0.403\nconsumer's risk 0.403", (2, .403), xytext=(3.4, .55), fontsize=8, arrowprops=dict(arrowstyle="-", color=RED))
style(ax, "OC curve, n = 100, c = 1", "Incoming defect rate p (%)", "Probability of acceptance"); fig.tight_layout(); fig.savefig(out / "5_5c.png"); plt.close(fig)
aoq = pp * Pa * 0.9; ix = aoq.argmax()
fig, ax = plt.subplots(figsize=(7.2, 3.4), dpi=200); ax.plot(100 * pp, 100 * aoq, color=BLUE, lw=2); ax.plot(100 * pp[ix], 100 * aoq[ix], "o", color=RED)
ax.annotate(f"AOQL {100*aoq[ix]:.2f}% at p = {100*pp[ix]:.1f}%", (100 * pp[ix], 100 * aoq[ix]), xytext=(4, .55), fontsize=8, arrowprops=dict(arrowstyle="-"))
style(ax, "Average outgoing quality (N = 1,000, n = 100, c = 1)", "Incoming defect rate p (%)", "AOQ (%)"); fig.tight_layout(); fig.savefig(out / "5_5c_aoq.png"); plt.close(fig)
# --- macro: ARL
rows = list(csv.DictReader(open(root / "simulation" / "simulation_results.csv")))
arl = [r for r in rows if r["test"] == "ARL"]
sh = [float(r["shift_or_p"]) for r in arl]
fig, ax = plt.subplots(figsize=(7.2, 3.4), dpi=200)
ax.semilogy(sh, [float(r["simulated"]) for r in arl], "o-", color=BLUE, label="Simulated (4,000 runs each)")
ax.semilogy(sh, [float(r["reference"]) for r in arl], "s--", color=RED, label="Theory")
ax.legend(frameon=False); style(ax, "x̄ chart: average run length after a mean shift (n = 6)", "Mean shift (process standard deviations)", "ARL (samples)")
fig.tight_layout(); fig.savefig(out / "macro_arl.png"); plt.close(fig)
print("charts done")

# ===== micro dataset charts (100 Hyundai Nishat defects) =====
areas = [("Content and pages", 45, 60), ("Forms and booking", 36, 53), ("Navigation", 9, 14), ("Performance", 3, 7), ("Site search", 4, 5), ("Security and transport", 3, 4)]
fig, axs = plt.subplots(1, 2, figsize=(9.2, 3.9), dpi=200, sharey=True)
for ax, idx, ttl in ((axs[0], 1, "By defect count (total 100)"), (axs[1], 2, "By severity-weighted risk (total 143)")):
    rows_ = sorted(areas, key=lambda r: -r[idx]); vals = np.array([r[idx] for r in rows_]); cp = 100 * vals.cumsum() / vals.sum()
    ax.bar(range(6), 100 * vals / vals.sum(), color=[BLUE, BLUE] + ["#c4c4b8"] * 4, width=.62)
    ax.plot(range(6), cp, "-o", color="#111", ms=3.5); ax.axhline(80, color=GREY, ls=":")
    ax.set_xticks(range(6)); ax.set_xticklabels([r[0].replace(" and ", "\nand ").replace(" ", "\n", 1) if len(r[0]) > 12 else r[0] for r in rows_], fontsize=6.5)
    for i, v in enumerate(vals): ax.text(i - 0.36 if i == 0 else i, 100 * v / vals.sum() + 2, str(v), ha="center", fontsize=7.5)
    ax.annotate(f"{cp[1]:.0f}%", (1, cp[1]), xytext=(1.15, cp[1] - 9), fontsize=8); style(ax, ttl, "", "Share of total (%)" if idx == 1 else "")
    ax.set_ylim(0, 108)
fig.tight_layout(); fig.savefig(out / "micro_pareto.png"); plt.close(fig)
mr = list(csv.DictReader(open(root / "micro" / "micro_results.csv"))); pv = [float(r["p"]) for r in mr]
pbar = .40; ucl = pbar + 3 * math.sqrt(pbar * (1 - pbar) / 10)
fig, ax = plt.subplots(figsize=(7.2, 3.3), dpi=200); x = np.arange(1, 11); line(ax, x, pv); limits(ax, 10, pbar, ucl, None)
ax.set_xticks(x); ax.set_xticklabels([f"{r['from'][4:]}–{r['to'][4:]}" for r in mr], fontsize=6.5)
style(ax, "Share of Medium and High defects per 10 consecutive defects (p chart)", "Defects BUG-nnn in discovery order", "Fraction Medium or High"); ax.set_ylim(0, 1)
fig.tight_layout(); fig.savefig(out / "micro_p.png"); plt.close(fig)
print("micro charts done")

# ===== macro dataset charts (SECOM) =====
import datetime as dt, re
md = root / "macro"
labs = sorted(dt.datetime.strptime(re.search(r'"(.*)"', l).group(1), "%d/%m/%Y %H:%M:%S") for l in open(md / "secom_labels.data"))
mp = np.loadtxt(md / "macro_p.csv", delimiter=","); pv_ = mp[:, 2]; kk_ = len(pv_)
pbar_ = float(pv_.mean()); ucl_ = pbar_ + 3 * math.sqrt(pbar_ * (1 - pbar_) / 50)
fig, ax = plt.subplots(figsize=(7.2, 3.5), dpi=200); x = np.arange(1, kk_ + 1); line(ax, x, pv_, hi=list(np.where(pv_ > ucl_)[0])); limits(ax, kk_, pbar_, ucl_, None)
ax.set_xticks(x[::3]); ax.set_xticklabels([labs[i * 50].strftime("%d %b") for i in range(0, kk_, 3)], fontsize=7)
style(ax, "SECOM: failing runs per 50 runs (p chart)", "Date of first run in the sample (2008)", "Fraction failing"); ax.set_ylim(0, .3)
fig.tight_layout(); fig.savefig(out / "macro_p.png"); plt.close(fig)
for q in (1, 2):
    arr = np.loadtxt(md / f"macro_sensor{q}.csv", delimiter=","); xb_, R_ = arr[:, 0], arr[:, 1]
    lim = list(csv.DictReader(open(md / f"macro_sensor{q}_limits.csv")))[0]; cl_, xu_, xl_, rb_, ru_ = (float(lim[k_]) for k_ in ("CL", "xU", "xL", "Rb", "rU"))
    n_ = len(xb_); xs = np.arange(1, n_ + 1); fig, (a, b) = plt.subplots(2, 1, figsize=(7.2, 5.4), dpi=200, sharex=True)
    for ax_, ser, c, u, l_, lab_ in ((a, xb_, cl_, xu_, xl_, "Subgroup mean"), (b, R_, rb_, ru_, None, "Range")):
        ax_.plot(xs, ser, "-", color=BLUE, lw=.8); ax_.axvspan(.5, 60.5, color="#fde68a", alpha=.35)
        ax_.hlines(c, .5, n_ + .5, color=GREEN, lw=1.3); ax_.hlines(u, .5, n_ + .5, color=RED, ls="--", lw=1.1)
        if l_ is not None: ax_.hlines(l_, .5, n_ + .5, color=RED, ls="--", lw=1.1)
        ax_.set_xlim(.5, n_ + 40); ax_.text(n_ + 4, u, "UCL", va="center", fontsize=7.5, color=RED); ax_.text(n_ + 4, c, "CL", va="center", fontsize=7.5, color=GREEN)
        if l_ is not None: ax_.text(n_ + 4, l_, "LCL", va="center", fontsize=7.5, color=RED)
        style(ax_, "", "", lab_)
    a.set_title(f"SECOM sensor {int(float(lim['id']))}: x̄ chart (shaded = first 60 subgroups that set the limits)", fontsize=10, fontweight="bold", loc="left"); b.set_title("R chart", fontsize=10, fontweight="bold", loc="left"); b.set_xlabel("Subgroup of 5 consecutive runs")
    fig.tight_layout(); fig.savefig(out / f"macro_sensor{q}.png"); plt.close(fig)
lots = np.loadtxt(md / "macro_lots.csv", delimiter=",")
paq = lambda p: sum(math.comb(20, r) * p**r * (1 - p)**(20 - r) for r in range(2))
fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.5), dpi=200)
a.bar(range(1, len(lots) + 1), 100 * lots, color=BLUE, width=.65); a.axhline(100 * lots.mean(), color=GREEN); style(a, "Failing runs in each lot of 100", "Lot (consecutive 100 runs)", "% failing")
pp_ = np.linspace(0, .2, 200); b.plot(100 * pp_, [paq(p) for p in pp_], color=BLUE, lw=2); b.plot(100 * lots, [paq(p) for p in lots], "o", color=RED, ms=4)
style(b, "OC curve n = 20, c = 1; dots = the 15 real lots", "Lot fraction defective (%)", "P(accept)")
fig.tight_layout(); fig.savefig(out / "macro_lots.png"); plt.close(fig)
print("macro charts done")
