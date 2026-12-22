"""Three checks. Usage: python3 test/checks.py <package folder>
1. The numbers typed from the article equal the result files the authors shipped.
2. Single precision, which Stata uses for new variables, does not move the shares.
3. The comparison can fail: changes made on purpose, one at a time."""
import os, re, sys
import numpy as np, pandas as pd
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(R, "code"))
from common import load, design, wls, wcov, HERE, OUT
from importlib import import_module
cmp_ = import_module("04_compare"); pkg = sys.argv[1]; L = []
def say(s): L.append(s); print(s)

T = pd.read_csv(f"{HERE}/printed_targets.tsv", sep="\t", dtype={"printed": str}); bad = 0
ROW = {"coef_td": 0, "se_td": 1, "coef_ind": 2, "se_ind": 3, "coef_exposure": 4, "se_exposure": 5, "coef_routine": 6, "se_routine": 7, "share": 8, "r2": 9, "n": 10}
ROW2 = {"coef_td": 0, "se_td": 1, "share": 2, "r2": 3, "first_stage_F": 4, "overid_p": 5, "n": 6}
F = {("Table I", "A"): "table_main_cd.tex", ("Table I", "B"): "table_main_cd_tech.tex", ("Table II", "A"): "table_technology_iv.tex"}
for _, t in T.iterrows():
    lines = open(f"{pkg}/results_sept21/results_groups/{F[(t.table, t.panel)]}").read().splitlines()
    cell = lines[(ROW if t.table == "Table I" else ROW2)[t.statistic]].split("&")[t.column]
    bad += re.sub(r"[()\\\s]", "", cell) != t.printed
say(f"1. Typed numbers against the authors' shipped files: {len(T) - bad} of {len(T)} equal")

d = load(pkg); IND, MAN, ROU = "icg_bea21_vadded_87_16", "ipums_sector_manufacturing_1980", "tdg_relative_spec_ro33"
def shares(d, weight=True, drop=None, formula="authors", dum=True):
    out = []
    w = d.popwts.to_numpy() if weight else np.ones(len(d)); y = d.change_wage_16.to_numpy()
    for m in "vt":
        td, al = f"tdg_ro33_bea21_{m}_cd_87_16", f"tdg_all_bea21_{m}_cd_87_16"
        for cols, k in (([td], 0), ([td, IND], 0), ([td, IND, MAN], 1), ([td, IND, MAN, al, ROU], 1)):
            cols = [c for c in cols if c != drop]; X = design(d, cols, k and dum); b, _, r2, _ = wls(y, X, w)
            x = d[td].to_numpy()
            if formula == "authors": out.append(b[1] * wcov(y, x, w) / wcov(y, y, w))
            else: out.append(r2 - (wls(y, np.delete(X, 1, 1), w)[2] if X.shape[1] > 2 else 0))
    return out
main = T[T.decides == "main"].printed.tolist(); base = shares(d)
s = d.copy()
for c in s.columns:
    if s[c].dtype == "float64": s[c] = s[c].astype("float32").astype("float64")
s["change_wage_16"] = (np.log(d.ipums_hrwage_2016) - np.log(d.ipums_hrwage_1980)).astype("float32").astype("float64")
say(f"2. Single precision: largest change in the eight shares {max(abs(np.array(shares(s)) - base)):.1e}")
say("3. Changes made on purpose (cells that pass the rule, cells that round to the printed digits, of 8)")
for nm, v in (("none, the translation as it is", base), ("no weights", shares(d, weight=False)),
              ("industry shifters left out", shares(d, drop=IND)), ("manufacturing share left out", shares(d, drop=MAN)),
              ("gender and education left out", shares(d, dum=False)),
              ("share as the gain in R-squared, not the authors' formula", shares(d, formula="gain"))):
    say(f"   {nm}: {sum(cmp_.passes(a, p) for a, p in zip(v, main))}, {sum(cmp_.rounds(a, p) for a, p in zip(v, main))}  " + " ".join(f"{a:.3f}" for a in v))
# Table II column 1 with a first stage that has the controls
IV = ["tdg_ro33_apr", "tdg_ro33_apmach_bea21_87_16", "tdg_ro33_apsoft_bea21_87_16"]
w, y, x = d.popwts.to_numpy(), d.change_wage_16.to_numpy(), d["tdg_ro33_bea21_v_cd_87_16"].to_numpy()
Z = np.hstack([d[IV].to_numpy(), design(d, [IND, MAN], True)]); xh = Z @ wls(x, Z, w)[0]
b = wls(y, np.hstack([xh[:, None], design(d, [IND, MAN], True)]), w)[0][0]; vy = wcov(y, y, w)
Z0 = design(d, IV); x0 = Z0 @ wls(x, Z0, w)[0]
say(f"   Table II column 1, share: fitted value without controls, as the authors {b * wcov(y, x0, w) / vy:.4f}; with controls {b * wcov(y, xh, w) / vy:.4f}; "
    f"with task displacement itself {b * wcov(y, x, w) / vy:.4f}")
open(f"{OUT}/checks.txt", "w").write("\n".join(L) + "\n")
