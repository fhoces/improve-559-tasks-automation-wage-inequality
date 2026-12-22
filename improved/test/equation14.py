"""Added by the second check. Equation 14 (page 1986) and the two controls of footnote 20 (page 1993), written on the
authors' intermediate files, beside the ready-made variables that Table I uses. Then the eight shares again, with the
measures rebuilt here. Usage: python3 test/equation14.py <package folder>
The scale 37/30 is not in the article, which says only that changes are re-scaled to 36 years (page 1987, footnote 16). It was
found in the first run (the same ratio for every group) and is in the authors' program 'alternative inference.do'.
The public sector counts as zero, as in the article (page 1987, footnote 13)."""
import os, sys
import numpy as np, pandas as pd
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(R, "code"))
from common import load, design, wls, wcov, OUT
pkg = sys.argv[1]; K = 37 / 30
W = ["indgroup_wages_all", "group_wages_all", "industry_wages_all", "indgroup_wages_rout_onet_p33", "industry_wages_rout_onet_p33"]
w = pd.read_stata(f"{pkg}/cleandata/exposure_files/wage_bills_demographics_1980.dta", columns=["group", "consolidated_bea"] + W)
i = pd.read_stata(f"{pkg}/cleandata/industry_files/industry_task_displacement.dta",
                  columns=["consolidated_bea", "td_bea21_v_cd_87_16", "td_bea21_t_cd_87_16"])
m = w.merge(i, on="consolidated_bea", how="left", validate="m:1"); m[W] = m[W].astype("float64")
assert set(m[m.td_bea21_v_cd_87_16.isna()].consolidated_bea) == {"Public sector"}, "an industry has no labor share change"
m = m.fillna({"td_bea21_v_cd_87_16": 0.0, "td_bea21_t_cd_87_16": 0.0})
expo = m.indgroup_wages_all / m.group_wages_all                                       # exposure of the group to the industry
rout = (m.indgroup_wages_rout_onet_p33 / m.indgroup_wages_all) / (m.industry_wages_rout_onet_p33 / m.industry_wages_all)
new = {"tdg_relative_spec_ro33": expo * rout}
for k in "vt":
    dec = -K * m[f"td_bea21_{k}_cd_87_16"]                                              # decline of the labor share
    new[f"tdg_ro33_bea21_{k}_cd_87_16"], new[f"tdg_all_bea21_{k}_cd_87_16"] = expo * rout * dec, expo * dec
new = pd.DataFrame({c: s.groupby(m.group).sum() for c, s in new.items()})
d = load(pkg).set_index("group"); assert set(new.index) == set(d.index); new = new.loc[d.index]; rows = []
for c in new:
    rows.append(["variable", c, "largest difference over 500 groups", f"{(new[c] - d[c]).abs().max():.1e}", ""])
e = d.copy(); e[new.columns] = new; IND, MAN, ROU = "icg_bea21_vadded_87_16", "ipums_sector_manufacturing_1980", "tdg_relative_spec_ro33"
def shares(d):
    y, w, out = d.change_wage_16.to_numpy(), d.popwts.to_numpy(), []
    for k in "vt":
        td, al = f"tdg_ro33_bea21_{k}_cd_87_16", f"tdg_all_bea21_{k}_cd_87_16"
        for cols, dum in (([td], 0), ([td, IND], 0), ([td, IND, MAN], 1), ([td, IND, MAN, al, ROU], 1)):
            out.append(wls(y, design(d, cols, dum), w)[0][1] * wcov(y, d[td].to_numpy(), w) / wcov(y, y, w))
    return out
for n, (a, b) in enumerate(zip(shares(e), shares(d))):
    rows.append(["share", f"Panel {'AB'[n // 4]} column {n % 4 + 1}", "with the rebuilt measures, with the ready-made ones", f"{a:.6f}", f"{b:.6f}"])
r = pd.DataFrame(rows, columns=["kind", "name", "what", "rebuilt", "ready_made"])
r.to_csv(f"{OUT}/equation14.tsv", sep="\t", index=False); print(r.to_string(index=False))
