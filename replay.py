"""Regenerate mEPSC values from S1 Data (pbio.3001432.s007.xlsx) of Srinivasan et al. 2021
(PLoS Biology) with NumPy only.

One program seeds NumPy's legacy Mersenne Twister with 5489 (the default MATLAB `rng('default')`
stream) and draws 1022 uniform numbers u[0..1021] in order.  Every column of Fig 7E, 7F, 9F and
9G is a + b*u over a consecutive slice of that stream; the Control columns of Fig 10B, 10C, 11B
and 11C use the same stream slices as the Fig 9F / 9G Control columns with a nearly identical map,
printed to 5 / 6 decimals.

Writes compare.csv (published, generated, diff) and exits non-zero unless every cell listed
below equals the published value.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = [p for p in HERE.glob("*.csv") if p.name != "compare.csv"][0]  # transcribed published values

SEED = 5489
N_DRAWS = 1022

# (sheet, column header, first stream position, a, b): value = a + b * u[start : start + n]
# Written in stream order. Full-precision cells (Excel stores 15 significant digits).
FULL = [
    ("Fig 9F", "MOV10 RNAi #2",          878, 6.4883,  0.865102),
    ("Fig 9F", "Control RNAi",           890, 10.4527, 1.4056908661),
    ("Fig 9F", "MOV10 RNAi #1",          902, 7.0598,  1.279744),
    ("Fig 9G", "Control RNAi",           915, 5.5565,  0.740868),
    ("Fig 9G", "MOV10 RNAi #2",          927, 5.1324,  2.370554),
    ("Fig 9G", "MOV10 RNAi #1",          939, 4.9856,  0.69189),
    ("Fig 7E", "Vehicle",                952, 10.115,  1.348668),
    ("Fig 7E", "Bicuculline",            961, 6.5775,  0.877),
    ("Fig 7E", "Rapamycin",              969, 10.5126, 1.589358),
    ("Fig 7E", "Bicuculline+Rapamycin",  978, 9.0523,  1.28019),
    ("Fig 7F", "Vehicle",                987, 4.23,    0.564),
    ("Fig 7F", "Bicuculline",            996, 5.005,   0.667334),
    ("Fig 7F", "Rapamycin",             1004, 4.752,   1.9008),
    ("Fig 7F", "Bicuculline+Rapamycin", 1013, 4.643,   0.656622),
]
# Control columns re-listed in later sheets, printed to `decimals` places:
# (sheet, column, first stream position, a, b, decimals); printed value = round(a + b*u, decimals).
# These maps are the roundest (a, b) that reproduce every printed cell; they are not unique.
ROUNDED = [
    ("Fig 10B", "Control RNAi", 890, 10.4527,   1.405693,  5),
    ("Fig 10C", "Control RNAi", 915, 5.5565003, 0.7408677, 6),
    ("Fig 11B", "Control RNAi", 890, 10.4527,   1.405693,  5),
    ("Fig 11C", "Control RNAi", 915, 5.5565003, 0.7408677, 6),
]
FULL_TOL = 1e-12   # published cells keep 15 significant digits; values here are 4-12
ROUND_TOL = 1e-9   # printed cell must equal round(generated, decimals)


def read_published():
    cols = {}
    with open(DATA, newline="") as f:
        for r in csv.DictReader(f):
            if r["row"].isdigit():
                cols.setdefault((r["sheet"], r["column"]), []).append((r["cell"], int(r["row"]), float(r["published"])))
    return cols


def main():
    u = np.random.RandomState(SEED).random_sample(N_DRAWS)   # = MATLAB rng('default'); rand(1022,1)
    pub = read_published()
    out, gen_cols = [], {}
    per_sheet = {}
    for sheet, col, start, a, b in FULL:
        cells = pub[(sheet, col)]
        g = a + b * u[start:start + len(cells)]
        gen_cols[(sheet, col)] = g
        for (cell, row, p), gi in zip(cells, g):
            out.append((sheet, cell, col, row, start + row - 1, "", p, float(gi), abs(p - gi) <= FULL_TOL))
    for sheet, col, start, a, b, dec in ROUNDED:
        cells = pub[(sheet, col)]
        g = a + b * u[start:start + len(cells)]
        for (cell, row, p), gi in zip(cells, g):
            ok = abs(p - round(float(gi), dec)) <= ROUND_TOL
            out.append((sheet, cell, col, row, start + row - 1, dec, p, float(gi), ok))
    with open(HERE / "compare.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["sheet", "cell", "column", "row", "stream_position", "printed_decimals",
                    "published", "generated", "diff"])
        for sheet, cell, col, row, pos, dec, p, gi, ok in out:
            d = p - gi
            w.writerow([sheet, cell, col, row, pos, dec, repr(p), repr(gi), 0 if d == 0 else f"{d:.2e}"])
    for sheet, cell, col, row, pos, dec, p, gi, ok in out:
        s = per_sheet.setdefault(sheet, [0, 0]); s[1] += 1; s[0] += ok
    for sheet, (k, n) in per_sheet.items():
        print(f"{sheet}: {k} of {n} cells reproduced")
    k = sum(o[-1] for o in out); n = len(out)
    print(f"{k} of {n} cells reproduced (S1 Data: Fig 7E, 7F, 9F, 9G, 10B, 10C, 11B, 11C).")
    return 0 if k == n else 1


if __name__ == "__main__":
    sys.exit(main())
