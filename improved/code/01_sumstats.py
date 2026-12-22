"""Data check before any regression: Table A-2 of the supplement, as shipped in table_sumstats.csv and
table_sumstats_tech.csv (group main.do, 'Table for summary statistics by exposure')."""
import sys, os
import numpy as np, pandas as pd
from common import load, OUT

def xtile(x, w, n=5):
    o = np.argsort(x, kind="stable"); xs, cw = x[o], np.cumsum(w[o]); tot = cw[-1]; cut = []
    for q in range(1, n):
        t = tot * q / n; i = int(np.searchsorted(cw, t, side="right"))
        eq = i > 0 and np.isclose(cw[i - 1], t, rtol=1e-12, atol=0)
        cut.append((xs[i - 1] + xs[i]) / 2 if eq else xs[i])
    return 1 + np.searchsorted(np.array(cut), x, side="left")

if __name__ == "__main__":
    pkg = sys.argv[1]; d = load(pkg); w = (d.ipums_hrwage_1980 * d.ipums_hours_1980_1980).to_numpy(); rows = []
    for m, f in (("v", "table_sumstats.csv"), ("t", "table_sumstats_tech.csv")):
        td = f"tdg_ro33_bea21_{m}_cd_87_16"
        ship = pd.read_csv(f"{pkg}/results_sept21/results_groups/{f}")
        q = xtile(d[td].to_numpy(), d.popwts.to_numpy())
        for i in range(6):
            s = np.ones(500, bool) if i == 0 else q == i
            for nm, ours, theirs in (("groups", s.sum(), ship.obs[i]),
                    ("mean task displacement", np.average(d[td][s], weights=w[s]), ship[td][i]),
                    ("mean wage change", np.average(d.change_wage_16[s], weights=w[s]), ship.change_wage_16[i])):
                rows.append([f, "all" if i == 0 else f"quintile {i}", nm, f"{ours:.8g}", f"{theirs:.8g}",
                             "equal" if abs(ours - theirs) < 1e-6 else "DIFFERS"])
    r = pd.DataFrame(rows, columns=["file", "groups", "statistic", "ours", "authors_file", "verdict"])
    r.to_csv(f"{OUT}/sumstats_check.tsv", sep="\t", index=False); print(r.to_string())
    # the condition of the plan: the two means over the 500 groups agree to three digits
    a = r[(r.groups == "all") & (r.statistic != "groups")]
    assert (abs(a.ours.astype(float) - a.authors_file.astype(float)) < 5e-4).all(), "STOP: data not as read"
