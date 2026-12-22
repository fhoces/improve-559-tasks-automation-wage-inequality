# Improvement of "Tasks, Automation, and the Rise in U.S. Wage Inequality" (Acemoglu and Restrepo)

Econometrica 90(5), September 2022, pages 1973-2016, https://doi.org/10.3982/ECTA19815 (NBER Working Paper 28920).

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy. The authors posted
processed data and 14 Stata programs, and the programs need Stata, a paid program. Here is a Python translation of the code behind
Table I and the first column of Table II, which runs on the authors' processed data without Stata, with checks against the printed
numbers. Everything is in `improved/`. No license for the authors' package was found, so this repository holds none of its files,
no line of their Stata programs and no table of their data.

## Where to get the original materials

- **The paper**: https://doi.org/10.3982/ECTA19815 (Econometrica). A working paper version is at http://www.nber.org/papers/w28920.
- **The authors' package** (processed data, 14 Stata programs, result files, readme and Appendix B; public, no sign-in, 508 MB):
  https://www.econometricsociety.org/publications/econometrica/2022/09/01/Tasks-Automation-and-the-Rise-in-US-Wage-Inequality/supp/19815_Data_and_Programs.zip
  The files used and their checksums are in `improved/inputs/SOURCES.tsv`. Unpack the zip in `improved/inputs/package/`, or give the
  folder where it is.
- **The authors' data archive page**, https://economics.mit.edu/people/faculty/daron-acemoglu/data-archive, links a later copy of the same
  kit and a second set of Stata programs (see section 2 of the report). Nothing from it is needed to run this work.
- **The full kit with the raw data** is offered by the authors by email. It was not asked for, and this work does not need it.

## Running

Python 3 with pandas, numpy and scipy (run with 3.11.11, 2.2.3, 1.26.4 and 1.13.1). The second route also needs R with haven and
fixest. From `improved/`, with the package unpacked in `inputs/package/` (or the folder given in its place):

    sh run_all.sh inputs/package                      # the eight shares of Table I, Table II column 1, the comparison
    python3 test/checks.py inputs/package             # typed numbers, single precision, changes made on purpose
    python3 test/equation14.py inputs/package         # task displacement rebuilt from equation 14
    Rscript test/second_route.R inputs/package out out/second_route.tsv

It takes seconds. Choices the paper does not settle are in `improved/out/choices.tsv`.
