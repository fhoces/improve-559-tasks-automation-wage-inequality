"""Loads the authors' processed data and holds the estimators used by the other scripts."""
import os
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("OUT559", os.path.join(HERE, "..", "out"))

TD = ["tdg_ro33_bea21_v_cd_87_16", "tdg_ro33_bea21_t_cd_87_16", "tdg_all_bea21_v_cd_87_16",
      "tdg_all_bea21_t_cd_87_16", "tdg_relative_spec_ro33", "icg_bea21_vadded_87_16",
      "tdg_ro33_apr", "tdg_ro33_apmach_bea21_87_16", "tdg_ro33_apsoft_bea21_87_16"]
O80 = ["ipums_hrwage_1980", "ipums_whours_1980", "ipums_sector_manufacturing_1980", "ipums_hours_1980_1980"]


def load(pkg):
    """group main.do, 'Data creation and groups' (the same lines open group iv.do)."""
    c = os.path.join(pkg, "cleandata")
    d = pd.read_stata(f"{c}/task_displacement_files/task_displacement_demographics_1980.dta",
                      columns=["group"] + TD, convert_categoricals=False)
    a = pd.read_stata(f"{c}/outcomes_files/outcomes_demographics_1980.dta", columns=["group"] + O80)
    b = pd.read_stata(f"{c}/outcomes_files/outcomes_demographics_2016.dta", columns=["group", "ipums_hrwage_2016"])
    d = d.merge(a, on="group", how="outer", validate="1:1").merge(b, on="group", how="outer", validate="1:1")
    d = d[d.group != ""].sort_values("group").reset_index(drop=True)
    num = TD + O80 + ["ipums_hrwage_2016"]
    d[num] = d[num].astype("float64")
    d["change_wage_16"] = np.log(d.ipums_hrwage_2016) - np.log(d.ipums_hrwage_1980)
    d["popwts"] = d.ipums_whours_1980
    p = d.group.str.split("_", expand=True)
    # men_a16_25_asian_college_american: part 1 gender, parts 2 and 3 age, part 4 race, part 5 education
    d["gender"], d["education"] = p[0], p[4]
    assert len(d) == 500 and d.group.nunique() == 500, "not 500 groups"
    assert not d[num + ["change_wage_16", "gender", "education"]].isna().any().any(), "missing values"
    assert (d.popwts > 0).all() and d.gender.nunique() == 2 and d.education.nunique() == 5
    return d


def dummies(d):
    """i.gender i.education, one level of each left out."""
    return pd.get_dummies(d[["gender", "education"]], drop_first=True).astype("float64")


def wcov(x, y, w):
    """Weighted covariance as in 'cor x y [aw=w], cov'. The divisor cancels in the shares."""
    w = w / w.sum(); mx, my = (w * x).sum(), (w * y).sum()
    return (w * (x - mx) * (y - my)).sum() * len(x) / (len(x) - 1)


def wls(y, X, w):
    """Weighted least squares, HC1 standard errors. X holds the constant. Returns b, se, R2, V."""
    n, k = X.shape; w = w * n / w.sum()
    XtXi = np.linalg.inv(X.T @ (X * w[:, None]))
    b = XtXi @ (X.T @ (w * y)); e = y - X @ b
    m = X * (w * e)[:, None]
    V = XtXi @ (m.T @ m) @ XtXi * n / (n - k)
    ybar = (w * y).sum() / n
    return b, np.sqrt(np.diag(V)), 1 - (w * e**2).sum() / (w * (y - ybar) ** 2).sum(), V


def design(d, cols, dum=False):
    parts = [np.ones((len(d), 1)), d[cols].to_numpy()]
    if dum:
        parts.append(dummies(d).to_numpy())
    return np.hstack(parts)
