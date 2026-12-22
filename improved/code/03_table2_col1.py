"""Table II, Panel A, column 1: group iv.do, program partialreg, branch iv, first call."""
import sys
import numpy as np, pandas as pd
from scipy.stats import chi2
from common import load, design, wls, wcov, OUT

d = load(sys.argv[1]); y, w = d.change_wage_16.to_numpy(), d.popwts.to_numpy(); n = len(d)
td = "tdg_ro33_bea21_v_cd_87_16"; x = d[td].to_numpy()
IV = ["tdg_ro33_apr", "tdg_ro33_apmach_bea21_87_16", "tdg_ro33_apsoft_bea21_87_16"]
CON = ["icg_bea21_vadded_87_16", "ipums_sector_manufacturing_1980"]
# the fitted value for the covariance: instruments only, no controls (choice C8)
Z0 = design(d, IV); xhat = Z0 @ wls(x, Z0, w)[0]
# two-stage least squares with the controls in both stages
C = design(d, CON, True); Z = np.hstack([d[IV].to_numpy(), C]); X = np.hstack([x[:, None], C])
wn = w * n / w.sum(); W = wn[:, None]
def gmm(A):
    G = X.T @ (W * Z); return np.linalg.solve(G @ A @ G.T, G @ A @ (Z.T @ (wn * y)))
A1 = np.linalg.inv(Z.T @ (W * Z)); b = gmm(A1); e = y - X @ b
G = X.T @ (W * Z); H = np.linalg.inv(G @ A1 @ G.T) @ G @ A1
S = (Z * (wn * e)[:, None]).T @ (Z * (wn * e)[:, None]); V = H @ S @ H.T      # no small-sample factor (C7)
r2 = 1 - (wn * e**2).sum() / (wn * (y - np.average(y, weights=wn)) ** 2).sum()
# first-stage F and overidentification test (C9)
g, _, _, Vg = wls(x, Z, w); F = g[:3] @ np.linalg.solve(Vg[:3, :3], g[:3]) / 3   # HC1: factor (n-k)/n on the Wald test
e2 = y - X @ gmm(np.linalg.inv(S)); mom = Z.T @ (wn * e2); J = mom @ np.linalg.solve(S, mom)
res = {"coef_td": b[0], "se_td": np.sqrt(V[0, 0]), "share": b[0] * wcov(y, xhat, w) / wcov(y, y, w),
       "r2": r2, "first_stage_F": F, "overid_p": chi2.sf(J, 2), "n": n}
pd.DataFrame([["Table II", "A", 1, k, v] for k, v in res.items()],
             columns=["table", "panel", "column", "statistic", "value"]).to_csv(
    f"{OUT}/table2_col1.tsv", sep="\t", index=False, float_format="%.8f")
