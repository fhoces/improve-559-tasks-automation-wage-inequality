"""Writes code/printed_targets.tsv: the printed numbers of the article, typed by hand from its pages.
Source: Econometrica 90(5), 2022. Table I, page 1992. Table II Panel A column 1, page 1995."""
import csv, os
P = {
 ("Table I", "A", "1992"): {
  "coef_td": ["-1.60","-1.32","-1.31","-1.66"], "se_td": ["0.09","0.16","0.19","0.44"],
  "coef_ind": [None,"0.21","0.31","0.35"], "se_ind": [None,"0.09","0.12","0.16"],
  "coef_exposure": [None,None,None,"0.18"], "se_exposure": [None,None,None,"0.66"],
  "coef_routine": [None,None,None,"0.07"], "se_routine": [None,None,None,"0.07"],
  "share": ["0.67","0.55","0.55","0.70"], "r2": ["0.67","0.70","0.84","0.84"], "n": ["500"]*4},
 ("Table I", "B", "1992"): {
  "coef_td": ["-1.65","-1.41","-1.36","-1.86"], "se_td": ["0.10","0.20","0.21","0.47"],
  "coef_ind": [None,"0.15","0.10","0.20"], "se_ind": [None,"0.11","0.14","0.16"],
  "coef_exposure": [None,None,None,"-0.68"], "se_exposure": [None,None,None,"0.80"],
  "coef_routine": [None,None,None,"0.10"], "se_routine": [None,None,None,"0.08"],
  "share": ["0.64","0.55","0.53","0.72"], "r2": ["0.64","0.66","0.83","0.83"], "n": ["500"]*4},
 ("Table II", "A", "1995"): {
  "coef_td": ["-1.23"], "se_td": ["0.19"], "share": ["0.50"], "r2": ["0.84"],
  "first_stage_F": ["846.91"], "overid_p": ["0.07"], "n": ["500"]},
}
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "printed_targets.tsv"), "w", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["table", "panel", "column", "statistic", "printed", "page", "decides"])
    for (t, p, page), d in P.items():
        for stat, vals in d.items():
            for i, v in enumerate(vals, 1):
                if v is not None:
                    dec = "main" if (t == "Table I" and stat == "share") else ("second" if stat == "share" else "check")
                    w.writerow([t, p, i, stat, v, page, dec])
