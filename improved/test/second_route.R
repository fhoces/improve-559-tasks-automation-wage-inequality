# Second route: the same regressions with the R package fixest, from the authors' files, not from the Python code.
# Usage: Rscript test/second_route.R <package folder> <folder with our results> <output file>
suppressMessages({library(haven); library(fixest)})
a <- commandArgs(TRUE); c0 <- file.path(a[1], "cleandata")
td <- as.data.frame(read_dta(file.path(c0, "task_displacement_files/task_displacement_demographics_1980.dta"),
  col_select = c("group", "tdg_ro33_bea21_v_cd_87_16", "tdg_ro33_bea21_t_cd_87_16", "tdg_all_bea21_v_cd_87_16",
    "tdg_all_bea21_t_cd_87_16", "tdg_relative_spec_ro33", "icg_bea21_vadded_87_16", "tdg_ro33_apr",
    "tdg_ro33_apmach_bea21_87_16", "tdg_ro33_apsoft_bea21_87_16")))
rd <- function(y) as.data.frame(read_dta(file.path(c0, sprintf("outcomes_files/outcomes_demographics_%d.dta", y))))
d <- merge(merge(td, rd(1980), by = "group"), rd(2016), by = "group"); stopifnot(nrow(d) == 500)
d$y <- log(d$ipums_hrwage_2016 / d$ipums_hrwage_1980); d$w <- d$ipums_whours_1980
s <- strsplit(d$group, "_"); d$gen <- factor(sapply(s, `[`, 1)); d$edu <- factor(sapply(s, `[`, 5))
d$ind <- d$icg_bea21_vadded_87_16; d$man <- d$ipums_sector_manufacturing_1980; d$rou <- d$tdg_relative_spec_ro33
share <- function(m, x, x2 = x) { v <- cov.wt(cbind(d$y, d[[x2]]), wt = d$w / sum(d$w))$cov
  unname(coef(m)[grep(paste0("^(fit_)?", x, "$"), names(coef(m)))] * v[1, 2] / v[1, 1]) }
out <- list()
for (p in c("A", "B")) {
  m <- if (p == "A") "v" else "t"
  d$x <- d[[sprintf("tdg_ro33_bea21_%s_cd_87_16", m)]]; d$all <- d[[sprintf("tdg_all_bea21_%s_cd_87_16", m)]]
  f <- list(y ~ x, y ~ x + ind, y ~ x + ind + man + gen + edu, y ~ x + ind + man + gen + edu + all + rou)
  for (j in 1:4) { e <- feols(f[[j]], d, weights = ~w, vcov = "hetero", notes = FALSE)
    out[[length(out) + 1]] <- data.frame(table = "Table I", panel = p, column = j,
      statistic = c("coef_td", "se_td", "share", "r2"), r_value = c(coef(e)["x"], se(e)["x"], share(e, "x"), r2(e, "r2"))) }
}
d$x <- d$tdg_ro33_bea21_v_cd_87_16
d$xhat <- fitted(feols(x ~ tdg_ro33_apr + tdg_ro33_apmach_bea21_87_16 + tdg_ro33_apsoft_bea21_87_16, d, weights = ~w))
e <- feols(y ~ ind + man + gen + edu | x ~ tdg_ro33_apr + tdg_ro33_apmach_bea21_87_16 + tdg_ro33_apsoft_bea21_87_16, d, weights = ~w)
out[[9]] <- data.frame(table = "Table II", panel = "A", column = 1, statistic = c("coef_td", "share"),
                       r_value = c(coef(e)["fit_x"], share(e, "x", "xhat")))
r <- do.call(rbind, out); rownames(r) <- NULL
o <- rbind(read.delim(file.path(a[2], "table1.tsv")), read.delim(file.path(a[2], "table2_col1.tsv")))
z <- merge(r, o); stopifnot(nrow(z) == nrow(r)); z$difference <- z$r_value - z$value
write.table(z, a[3], sep = "\t", quote = FALSE, row.names = FALSE)
cat(sprintf("%d numbers compared, largest difference %.1e\n", nrow(z), max(abs(z$difference))))
cat(R.version.string, "haven", as.character(packageVersion("haven")), "fixest", as.character(packageVersion("fixest")), "\n")
