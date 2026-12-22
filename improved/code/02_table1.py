"""Table I: the eight regressions of group main.do, 'Table 1: Main table summarizing results'."""
import sys
import pandas as pd
from common import load, design, wls, wcov, OUT

d = load(sys.argv[1]); y, w = d.change_wage_16.to_numpy(), d.popwts.to_numpy(); rows = []
IND, MAN, ROU = "icg_bea21_vadded_87_16", "ipums_sector_manufacturing_1980", "tdg_relative_spec_ro33"
for panel, m in (("A", "v"), ("B", "t")):
    td, al = f"tdg_ro33_bea21_{m}_cd_87_16", f"tdg_all_bea21_{m}_cd_87_16"
    for col, (cols, dum) in enumerate((([td], 0), ([td, IND], 0), ([td, IND, MAN], 1), ([td, IND, MAN, al, ROU], 1)), 1):
        X = design(d, cols, dum); b, se, r2, _ = wls(y, X, w)
        x = d[td].to_numpy()
        res = {"share": b[1] * wcov(y, x, w) / wcov(y, y, w), "r2": r2, "n": len(d)}
        for nm, v in (("td", td), ("ind", IND), ("exposure", al), ("routine", ROU)):
            if v in cols:
                j = 1 + cols.index(v); res["coef_" + nm], res["se_" + nm] = b[j], se[j]
        rows += [["Table I", panel, col, k, v] for k, v in res.items()]
pd.DataFrame(rows, columns=["table", "panel", "column", "statistic", "value"]).to_csv(
    f"{OUT}/table1.tsv", sep="\t", index=False, float_format="%.8f")
