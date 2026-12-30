# Improvement report: Tasks, Automation, and the Rise in U.S. Wage Inequality

| | |
|---|---|
| Study | Tasks, Automation, and the Rise in U.S. Wage Inequality |
| Authors | Daron Acemoglu and Pascual Restrepo, 2022 |
| Version used | Econometrica 90(5), September 2022, pages 1973-2016, https://doi.org/10.3982/ECTA19815 |
| Census score before | 3 of 6: licensed software, needs Stata |
| Census score after | 5 of 6: our translation of the authors' code runs from the processed data they posted, and the main number matches; marks "our translation" and "processed data" |
| Date | 22 December 2026 |
| Done by | Fable 5.2 (plan, 20 November 2026) and Claude Opus 5.6 (code, checks, report; then a second check by another agent on the same model), under the census project's improvement protocol |
| Cost | 3.59 dollars at API list prices: 1.64 for the translation and its checks and 1.95 for the second check, both of 22 December |

## 1. Summary
The authors posted their data and code, but the code needs Stata, a paid program. This work adds a Python translation of
the code behind Table I, which runs on the authors' processed data without Stata. The eight shares of wage changes explained
by task displacement (Table I, page 1992) all round to the printed digits, which moves the study from 3 to 5 of 6.

## 2. What the authors published
- **The journal's package**, on the Econometric Society page of the article: cleaned data, 14 Stata programs, the authors'
  result files, a readme and Appendix B. The readme says that this is the "minimal" kit. It leaves out the raw data and the
  programs that clean them, and offers a "full" kit by email. The full kit has not been asked for.
- **The data archive page of Daron Acemoglu**, https://economics.mit.edu/people/faculty/daron-acemoglu/data-archive, opened
  on 22 December 2026, after the results below were done. It links "Replication Files" in a Dropbox folder. That folder is
  a later copy of the same minimal kit. Its cleaned data are identical file by file, and so are the two programs translated here. It
  adds a second set of 34 Stata programs, of September and October 2022, and one small raw file, on commuting zones. The second set has
  later versions of the two programs under the same names. For Table I and the first column of Table II they have the same
  regressions and the same formula for the share. They only multiply each instrument by a constant, which changes no
  result. One program of the second set (`bootstrapping method.do`) builds the measure of Panel A from the intermediate files. Some
  of the others call raw industry files that are not in the folder. All its programs are in Stata.
- Other places searched on 18 November 2026: GitHub, Zenodo, Harvard Dataverse, OSF and two web searches. Nothing more by
  the authors was found.
- Not looked at: Pascual Restrepo's own page.

## 3. What was improved
All code is in `code/`. It covers the chain that ends in Table I, and the first column of Table II.

- `01_sumstats.py` checks the data before any regression, against the authors' own summary files.
- `02_table1.py` estimates the eight regressions of Table I. It then computes the share of the variance of wage changes that
  task displacement explains, with the formula of the authors' code (footnote 19 of the article, page 1993).
- `03_table2_col1.py` estimates the instrumental variables regression of Table II, Panel A, column 1.
- `04_compare.py` sets every result beside the printed number.
- `test/equation14.py`, added by the second check, rebuilds the measures of task displacement from the authors' intermediate files.

## 4. How it was checked
One agent wrote the code and ran the checks. The choices, the match rule, the printed numbers and the code were fixed before
any regression ran (`out/frozen.txt`), by that agent's account. The second check found the same checksums and file times in that
order. It cannot rule out an earlier trial.

A second agent then ran everything again and read the translation line by line against the two Stata programs. All results
were identical, also from a fresh copy of the package. It found no error in the code and changed none of it. It added one test (`test/equation14.py`). It corrected this
report in three places: a program that builds the measures does exist (section 2), the count of summary numbers compared, and
two numbers that repeat the main ones (both below).

- **Main numbers: all eight match.** The rule was the same sign, and either equal at two digits or within 4 percent. All
  eight are equal at two digits, the stricter test.

| Share of wage changes explained, Table I, page 1992 | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| Panel A, published | 0.67 | 0.55 | 0.55 | 0.70 |
| Panel A, this work | 0.6700 | 0.5546 | 0.5482 | 0.6959 |
| Panel B, published | 0.64 | 0.55 | 0.53 | 0.72 |
| Panel B, this work | 0.6432 | 0.5498 | 0.5288 | 0.7227 |

- **The low end of the range matches.** The share in Table II, Panel A, column 1 (page 1995) is 0.4994, printed 0.50.
- **The other printed numbers of the same columns: 58 of 58 equal at the printed digits.** These are estimates, standard
  errors, R2, the first-stage F (846.91), the overidentification p-value (0.07) and nine counts of 500 groups. Eleven of the 58
  add nothing. The nine counts are a condition of the code, which stops at any other number. The two R2 of column 1 equal the
  share by construction, because that regression has one variable.
- **No compared result is read from a file that already holds it.** The regressions read three data files. The authors' result
  files are opened only to be set beside our numbers. The measures of task displacement are ready-made inputs (section 5).
- **The data are read as the authors read them.** The authors' two summary files hold 132 numbers. We compared 36, and all
  agree: the group counts by quintile (191, 141, 63, 69 and 36 for the first measure) and the weighted means of task displacement and
  of the wage change. The other 96, on variables Table I does not use or uses in another form, were not compared. `code/01_sumstats.py` writes this
  comparison to `out/sumstats_check.tsv`. That file is not in the repository, because it quotes the authors' summary numbers.
- **The merge loses nothing.** The authors merge seven outcome files. None holds a group outside the 500, no variable used here
  is in two files, and none has a missing value. No term of any regression is collinear, so Stata would drop none.
- **The measures of task displacement can be rebuilt.** Equation 14 and the two controls of footnote 20, computed from the
  authors' wage bills by group and industry and their labor share changes by industry, give the five ready-made variables of
  Table I. The largest difference is 0.00000004 (`out/equation14.tsv`). The eight shares do not change at six digits.
- **The printed numbers were typed correctly.** All 67 equal the result files the authors shipped, and the second check read them
  again on the printed pages.
- **A second route agrees.** A separate R script reads the authors' files again and estimates with the package fixest. The
  34 numbers it gives differ by less than 0.00000001.
- **Single precision, which Stata uses for new variables**, moves the eight shares by at most 0.0000002. Table II, column 1,
  keeps its share of 0.4994 and its F of 846.91.
- **A second run into an empty folder** gave identical files.
- **The comparison can fail.** Five changes were made on purpose, one at a time (`out/checks.txt`). Without weights, no cell
  passes. The other four changes leave between 2 and 6 cells passing. All five fail the rule.

## 5. What it does not do
- **What the match shows:** the authors' programs, as translated here and run on the posted files, give the printed numbers.
  Stata itself was not run. **What it does not show:** that the processed files were built correctly, or that task
  displacement causes the wage changes.
- It does not go back to the raw data, which are not posted, nor are the programs that clean them. That is why 6 of 6 is not
  reached. The main run takes the measures of task displacement (equation 14, page 1986) ready-made. The test of section 4 goes one
  step further back, to files that are also processed: wage bills by group and industry, and labor share changes by industry.
  For Panel B those changes are themselves predictions from an industry regression, which was not run again.
- It does not compute the sentence "between 50% and 70%" (page 1973). No program of the authors does. The cells it rests on
  run from 0.53 to 0.72 in Table I, and 0.50 is in Table II.
- It does not cover the general equilibrium results (Table VIII, page 2011), the other columns of Table II, or the other tables
  and figures.
- It says little about artificial intelligence. The article covers 1980 to 2016, and says that AI is not present for most of
  that period (page 1986, footnote).

## 6. Choices the paper does not state
All but one are in `out/choices.tsv`. The scale of equation 14 is not, because that file was fixed before the test was added.
The ones that matter most:

- **Which numbers are the main ones.** The eight shares of Table I, because the abstract gives only a range. The project
  lead has not confirmed this choice or the match rule.
- **Python in place of R**, which the plan named. R is used for the second route.
- **The share is not a gain in R2.** It is the estimate times the covariance of the outcome and task displacement, over the
  variance of the outcome. Columns 2 to 4 would be far lower with the gain in R2 (0.02 to 0.27).
- **Table II.** The authors' code multiplies the estimate by the covariance with a fitted value from the instruments alone,
  without the controls. The article does not say so. It was kept. With the controls the share would be 0.51.
- **The scale of equation 14**, used only in the test. The article says that changes are re-scaled to 36 years (page 1987, footnote
  16). The posted measures use 37/30. The first run of the test showed the factor, equal for every group, and the authors'
  program `alternative inference.do` has it. The public sector counts as zero, as the article says (page 1987, footnote 13).
- **Stata's rules** for weights, robust standard errors and weighted quintiles are taken as we know them. The equal numbers
  above support them.

## 7. How to get the data
The package is public and needs no sign-in:
https://www.econometricsociety.org/publications/econometrica/2022/09/01/Tasks-Automation-and-the-Rise-in-US-Wage-Inequality/supp/19815_Data_and_Programs.zip
(508 MB). Three of its data files are used: `task_displacement_demographics_1980.dta`, `outcomes_demographics_1980.dta` and
`outcomes_demographics_2016.dta`. The test of equation 14 uses two more, `wage_bills_demographics_1980.dta` and
`industry_task_displacement.dta`. The checksums are in `inputs/SOURCES.tsv`. No license for the package was found. For that reason
this repository holds none of its files, no line of the authors' Stata programs and no table of their data.

## 8. How to run it
Python 3 with pandas, numpy and scipy. Run with Python 3.11.11, pandas 2.2.3, numpy 1.26.4 and scipy 1.13.1. The second
route also needs R with haven and fixest (run with R 4.4.0, haven 2.5.4 and fixest 0.14.0). It takes seconds.

From the folder `improved/`:

```
sh run_all.sh <folder of the unpacked package>
python3 test/checks.py <folder of the unpacked package>
python3 test/equation14.py <folder of the unpacked package>
Rscript test/second_route.R <folder of the unpacked package> out out/second_route.tsv
```

## 9. Files
- `README.md` (top of the repository): what this is, where to get the original materials, how to run.
- `IMPROVEMENT-REPORT.md`: this report.
- `improved/README.md`: the scripts and the authors' programs they translate.
- `improved/run_all.sh`; `improved/code/`, the scripts and the printed numbers; `improved/out/`, the choices, the results and the
  comparisons; `improved/test/`, the second route, the checks and the test of equation 14; `improved/inputs/SOURCES.tsv`, the list
  of files to download.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 5 of 6, does not change.
