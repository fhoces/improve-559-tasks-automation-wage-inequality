# Tasks, Automation, and the Rise in U.S. Wage Inequality: a Python translation of the code behind Table I

Daron Acemoglu and Pascual Restrepo, "Tasks, Automation, and the Rise in U.S. Wage Inequality", Econometrica 90(5), 2022,
pages 1973-2016. The authors posted processed data and 14 Stata programs. This folder translates the part that gives Table I
and the first column of Table II into Python, so it runs without Stata. The full account is in [IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).

## Input
Download the package of the journal (address and checksums in `inputs/SOURCES.tsv`) and unpack it in `inputs/package/`, or
give the folder where it is. This folder holds no data and no file of the authors.

## Scripts and the authors' programs
| Script | Authors' program | Gives |
|---|---|---|
| `code/01_sumstats.py` | "group main.do", part on Table A-2 | counts and means by quintile, beside the authors' result files |
| `code/02_table1.py` | "group main.do", part on Table 1 | Table I, both panels |
| `code/03_table2_col1.py` | "group iv.do", first call | Table II, Panel A, column 1 |
| `code/04_compare.py` | none | our numbers against the printed ones, and the match rule |
| `code/common.py` | the opening lines of both programs | reading, merging, estimators |
| `code/make_targets.py` | none | the printed numbers, typed from the article |
| `test/equation14.py` | none, written from equation 14 | the task displacement measures, rebuilt from the intermediate files |

## How to run
    sh run_all.sh <folder of the unpacked package>
    python3 test/checks.py <folder of the unpacked package>
    python3 test/equation14.py <folder of the unpacked package>
    Rscript test/second_route.R <folder of the unpacked package> out out/second_route.tsv

It takes seconds. Run with Python 3.11.11, pandas 2.2.3, numpy 1.26.4 and scipy 1.13.1. The second route used R 4.4.0,
haven 2.5.4 and fixest 0.14.0.

## Results
In `out/`: `comparison.tsv` (67 numbers beside the printed ones), `verdict.txt`, `checks.txt`,
`second_route.tsv`, `equation14.tsv`, `choices.tsv` (every choice) and `frozen.txt` (checksums of code and choices before any regression).

`code/01_sumstats.py` also writes `out/sumstats_check.tsv`, our 36 summary numbers beside the authors' (group counts by
quintile, weighted means of task displacement and of the wage change). It is not in the repository, because it quotes the authors'
numbers, and no other script reads it.
