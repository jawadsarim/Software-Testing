"""Independent Python check of the macro (SECOM) figures printed by qc_macro.m."""
import numpy as np, datetime as dt, re, math
from pathlib import Path
d = Path(__file__).resolve().parent.parent / "macro"
X = np.genfromtxt(d / "secom.data")
lab = [(int(l.split()[0]), dt.datetime.strptime(re.search(r'"(.*)"', l).group(1), "%d/%m/%Y %H:%M:%S")) for l in open(d / "secom_labels.data")]
y = np.array([a for a, _ in lab]); t = [b for _, b in lab]; o = np.argsort(t); X = X[o]; y = y[o]; t = [t[i] for i in o]; fail = y == 1
N = len(y); k = N // 50; bad = np.array([fail[i*50:(i+1)*50].sum() for i in range(k)]); pbar = bad.sum() / (k * 50)
ucl = pbar + 3 * math.sqrt(pbar * (1 - pbar) / 50)
print(f"N={N} fails={fail.sum()} pbar={pbar:.4f} UCL={ucl:.4f} out={[i+1 for i in np.where(bad/50 > ucl)[0]]}")
good = [j for j in range(590) if np.isnan(X[:, j]).mean() < .05 and np.nanstd(X[:, j]) > 0]
def corr(j):
    v = X[:, j]; m = ~np.isnan(v); return abs(np.corrcoef(v[m], fail[m].astype(float))[0, 1])
pick = sorted(good, key=lambda j: -corr(j))[:2]
for j in pick:
    v = X[:, j].copy(); v[np.isnan(v)] = np.nanmean(v); kk = N // 5; G = v[:kk*5].reshape(kk, 5); xb = G.mean(1); R = G.max(1) - G.min(1)
    cl, rb = xb[:60].mean(), R[:60].mean(); xu, xl, ru = cl + .577 * rb, cl - .577 * rb, 2.114 * rb
    print(f"sensor {j+1} corr={corr(j):.3f} CL={cl:.3f} UCL={xu:.3f} LCL={xl:.3f} Rbar={rb:.3f} UCL_R={ru:.3f} outside={((xb[60:]>xu)|(xb[60:]<xl)).sum()} R_above={(R[60:]>ru).sum()}")
pl = np.array([fail[i*100:(i+1)*100].mean() for i in range(N // 100)])
pa = lambda p: sum(math.comb(20, r) * p**r * (1 - p)**(20 - r) for r in range(2))
print(f"lots={len(pl)} mean={pl.mean():.3f} Pa(mean)={pa(pl.mean()):.4f} Pa(2%)={pa(.02):.4f} Pa(10%)={pa(.1):.4f} mean lot Pa={np.mean([pa(p) for p in pl]):.4f}")
