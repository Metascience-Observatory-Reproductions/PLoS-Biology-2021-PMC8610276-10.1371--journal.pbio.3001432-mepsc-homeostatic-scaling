"""Consistency checks for the S1 Data mEPSC sheets (no generator needed except checks 1 and 8).
Run after replay.py.  Needs numpy and scipy; check 8 also needs openpyxl and sources/pbio.3001432.s007.xlsx.
"""
import csv
import itertools
import warnings
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
DATA = [p for p in HERE.glob("*.csv") if p.name != "compare.csv"][0]
SHEETS = ["Fig 7E", "Fig 7F", "Fig 9F", "Fig 9G", "Fig 10B", "Fig 10C", "Fig 11B", "Fig 11C"]

vals, stat = {}, {}
for r in csv.DictReader(open(DATA, newline="")):
    key = (r["sheet"], r["column"])
    if r["row"].isdigit():
        vals.setdefault(key, []).append(float(r["published"]))
    else:
        stat.setdefault(key, {})[r["row"]] = float(r["published"])
V = {k: np.array(v) for k, v in vals.items()}
cmp_rows = list(csv.DictReader(open(HERE / "compare.csv", newline="")))
u = np.random.RandomState(5489).random_sample(30000)


def sem(x):
    return x.std(ddof=1) / np.sqrt(len(x))


print("1. Stream layout (one program, seed 5489, draws in order)")
blocks = {}
for r in cmp_rows:
    if r["sheet"] in ("Fig 7E", "Fig 7F", "Fig 9F", "Fig 9G"):
        blocks.setdefault((r["sheet"], r["column"]), []).append(int(r["stream_position"]))
prev_end = None
for (sh, col), pos in sorted(blocks.items(), key=lambda kv: kv[1][0]):
    gap = "" if prev_end is None else f"  (gap to previous block: {pos[0] - prev_end - 1})"
    print(f"   {sh:7s} {col:22s} n={len(pos):2d} positions {pos[0]}-{pos[-1]}{gap}")
    prev_end = pos[-1]
tot = sum(len(p) for p in blocks.values())
print(f"   {len(blocks)} columns, {tot} cells, positions {min(min(p) for p in blocks.values())}-{prev_end} "
      f"= {prev_end - min(min(p) for p in blocks.values()) + 1} consecutive draws; positions 0-877 not found in any column of these sheets")

print("\n2. Summary rows (Mean Average, Standard Deviation, Standard Error) recomputed from the listed values")
worst = 0.0
bad = []
for (sh, col), s in sorted(stat.items(), key=lambda kv: SHEETS.index(kv[0][0])):
    x = V[(sh, col)]
    calc = {"mean": x.mean(), "sd": x.std(ddof=1), "se": sem(x)}
    for k in calc:
        d = abs(calc[k] - s[k])
        worst = max(worst, d / abs(s[k]))
        if d / abs(s[k]) > 1e-9:
            bad.append((sh, col, k, s[k], calc[k]))
print(f"   {len(stat)} columns x 3 rows: largest relative difference {worst:.1e}; rows not matching to 1e-9: {len(bad)}")
for b in bad:
    print("   ", b)

print("\n3. Statements in the Results compared with the sheets (difference of means +/- sqrt(SEM1^2+SEM2^2))")
claims = [
    ("Fig 9F", "Control RNAi", "MOV10 RNAi #1", "3.43 +/- 0.16 pA (MOV10 shRNA#1)"),
    ("Fig 9F", "Control RNAi", "MOV10 RNAi #2", "4.35 +/- 0.14 pA (MOV10 shRNA#2)"),
    ("Fig 7E", "Bicuculline+Rapamycin", "Bicuculline", "2.76 +/- 0.13 pA (rapamycin + bicuculline vs bicuculline)"),
    ("Fig 11B", "Trim32 RNAi + Bicuculline", "Control RNAi + Bicuculline", "2.82 +/- 0.23 pA (Trim32 RNAi + bic vs bic)"),
    ("Fig 11B", "Trim32 RNAi", "Control RNAi", "1.65 +/- 0.25 pA (Trim32 RNAi vs control)"),
]
for sh, c1, c2, text in claims:
    x, y = V[(sh, c1)], V[(sh, c2)]
    print(f"   {sh}: {c1} - {c2} = {x.mean() - y.mean():.2f} +/- {np.hypot(sem(x), sem(y)):.2f}   | paper: {text}")
print("   group sizes (captions: Fig 7 n = 8-9; Fig 9 n = 12-13; Fig 10 n = 12-18; Fig 11 n = 12-16):")
for sh in SHEETS:
    print(f"   {sh}: " + ", ".join(f"{c}={len(v)}" for (s, c), v in V.items() if s == sh))

print("\n4. One-way ANOVA per sheet (the captions say 'One-way ANOVA and Fisher's LSD')")
for sh in SHEETS:
    groups = [v for (s, c), v in V.items() if s == sh]
    F, p = stats.f_oneway(*groups)
    print(f"   {sh}: F = {F:.1f}, p = {p:.1e}")

print("\n5. Columns re-listed across sheets")
def same(a, b, dec=None):
    x, y = V[a], V[b]
    return len(x) == len(y) and np.allclose(x, y, rtol=0, atol=1e-12 if dec is None else 10 ** -dec / 2 + 1e-12)
print("   Control RNAi, Fig 10B == Fig 11B:", same(("Fig 10B", "Control RNAi"), ("Fig 11B", "Control RNAi")))
print("   Control RNAi, Fig 10C == Fig 11C:", same(("Fig 10C", "Control RNAi"), ("Fig 11C", "Control RNAi")))
print("   Control RNAi + Bicuculline, Fig 10B == Fig 11B:", same(("Fig 10B", "Control RNAi + Bicuculline"), ("Fig 11B", "Control RNAi + Bicuculline")))
print("   Control RNAi + Bicuculline, Fig 10C == Fig 11C:", same(("Fig 10C", "Control RNAi + Bicuculline"), ("Fig 11C", "Control RNAi + Bicuculline")))
for a, b, dec in [(("Fig 9F", "Control RNAi"), ("Fig 10B", "Control RNAi"), 5), (("Fig 9G", "Control RNAi"), ("Fig 10C", "Control RNAi"), 6)]:
    d = V[b] - V[a]
    n_off = int(np.sum(np.abs(np.round(V[a], dec) - V[b]) > 1e-9))
    print(f"   {a[0]} Control vs {b[0]} Control: max |difference| {np.abs(d).max():.1e}; cells that differ from round({a[0]} value, {dec}): {n_off} of {len(d)}")

print("\n6. Affine constants: value = a + b*u; ratio b/a per column (from replay.py)")
src = (HERE / "replay.py").read_text()
ns = {}
exec(src[src.index("FULL = ["):src.index("FULL_TOL")], {}, ns)
for sh, col, st, a, b in ns["FULL"]:
    print(f"   {sh:7s} {col:22s} a = {a:<9g} b = {b:<12g} b/a = {b / a:.6f}   (2/15 = {2 / 15:.6f})")
n215 = sum(abs(b / a - 2 / 15) < 3e-6 for _, _, _, a, b in ns["FULL"])
print(f"   columns with b/a within 3e-6 of 2/15: {n215} of {len(ns['FULL'])}")

print("\n7. Columns in the Fig 10B/10C/11B/11C sheets that are not on the stream")
unmatched = [(k, v) for k, v in V.items() if k[0] in ("Fig 10B", "Fig 10C", "Fig 11B", "Fig 11C") and k[1] != "Control RNAi"]
from numpy.lib.stride_tricks import sliding_window_view
for (sh, col), x in unmatched:
    n = len(x)
    W = sliding_window_view(u, n)
    wc = W - W.mean(1, keepdims=True)
    xc = x - x.mean()
    r = (wc @ xc) / np.sqrt((wc ** 2).sum(1) * (xc ** 2).sum())
    i = int(np.argmax(r))
    print(f"   {sh:7s} {col:28s} n={n:2d} best correlation with any slice of draws 0-29999: {r[i]:.4f} (start {i})")
allv = np.concatenate([v for _, v in unmatched])
uniq = len(set(np.round(allv, 4)))
print(f"   these {len(unmatched)} columns hold {len(allv)} values, {uniq} distinct; 4-decimal values, e.g. 5.0316 appears "
      f"{int(np.sum(np.isclose(allv, 5.0316)))} times")
def repeated_runs(seqs, k=3):
    seen = {}
    for name, x in seqs:
        for i in range(len(x) - k + 1):
            seen.setdefault(tuple(np.round(x[i:i + k], 4)), []).append((name, i + 1))
    return {t: v for t, v in seen.items() if len(v) > 1}
runs = repeated_runs([(f"{s} {c}", x) for (s, c), x in unmatched])
sheetwise = {t: v for t, v in runs.items() if len({n for n, _ in v}) > 1 or len(v) > 1}
t = (5.0316, 5.791, 5.1949)
print(f"   the run of three values {t} occurs {len(runs.get(t, []))} times: " + "; ".join(f"{n} from row {i}" for n, i in runs.get(t, [])))

print("\n8. Whole-workbook scan (needs openpyxl and sources/pbio.3001432.s007.xlsx)")
xlsx = HERE / "sources" / "pbio.3001432.s007.xlsx"
try:
    import openpyxl
    warnings.filterwarnings("ignore")
    wb = openpyxl.load_workbook(xlsx, data_only=True)
except Exception as e:  # noqa: BLE001
    print("   skipped:", type(e).__name__)
    wb = None
if wb is not None:
    s3 = u[:3000]
    hits = []
    n_runs = 0
    for ws in wb:
        lines = {"col": {}, "row": {}}
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, (int, float)) and not isinstance(c.value, bool):
                    lines["col"].setdefault(c.column_letter, []).append((c.row, c.value))
                    lines["row"].setdefault(c.row, []).append((c.column, c.value))
        for kind, L in lines.items():
            for key, items in L.items():
                runs_, cur = [], [items[0]]
                for it in items[1:]:
                    if it[0] == cur[-1][0] + 1:
                        cur.append(it)
                    else:
                        runs_.append(cur); cur = [it]
                runs_.append(cur)
                for run in runs_:
                    x = np.array([q[1] for q in run], float)
                    n = len(x)
                    if n < 4 or np.ptp(x) == 0:
                        continue
                    n_runs += 1
                    W = sliding_window_view(s3, n)
                    wc = W - W.mean(1, keepdims=True)
                    xc = x - x.mean()
                    r = (wc @ xc) / np.sqrt((wc ** 2).sum(1) * (xc ** 2).sum())
                    i = int(np.argmax(r))
                    if r[i] > 0.99999:
                        b1, a1 = np.polyfit(s3[i:i + n], x, 1)
                        hits.append((ws.title, kind, key, n, i, r[i], float(np.abs(x - (a1 + b1 * s3[i:i + n])).max()), float(np.abs(x).max())))
    print(f"   {len(wb.sheetnames)} sheets, {n_runs} runs of >= 4 numbers (columns and rows); runs with correlation > 0.99999 to a slice of draws 0-2999: {len(hits)}")
    full = [h for h in hits if h[3] >= 8]
    print(f"   of these, runs of >= 8 values: {len(full)} (Fig 7E, 7F, 9F, 9G, 10B, 10C, 11B, 11C; positions below)")
    for h in hits:
        extra = f"  max residual of the straight-line fit {h[6]:.1e} (largest value {h[7]:.1f})" if h[3] < 8 else ""
        print(f"   {h[0]} {h[1]} {h[2]} n={h[3]} start={h[4]} r={h[5]:.8f}{extra}")
    print("   (the Fig 12F row hits have 4 values each and do not fit to the printed precision: chance)")
    # transcription check
    mism = 0
    for r in csv.DictReader(open(DATA, newline="")):
        v = wb[r["sheet"]][r["cell"]].value
        if abs(float(v) - float(r["published"])) > 0:
            mism += 1
    print(f"   transcription: cells of the CSV that differ from the workbook: {mism}")
