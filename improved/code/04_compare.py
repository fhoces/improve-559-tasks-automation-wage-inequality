"""Sets every result beside the printed number and applies the match rule fixed before the run (choices C2 and C3)."""
import sys, os
from decimal import Decimal, ROUND_HALF_UP
import pandas as pd
from common import OUT, HERE

def rounds(v, printed):
    q = Decimal(1).scaleb(-(len(printed.split(".")[1]) if "." in printed else 0))
    return Decimal(repr(v)).quantize(q, ROUND_HALF_UP) == Decimal(printed)

def passes(v, printed):
    p = float(printed); return rounds(v, printed) or (v * p > 0 and abs(v - p) <= 0.04 * abs(p))

if __name__ == "__main__":
    t = pd.read_csv(f"{HERE}/printed_targets.tsv", sep="\t", dtype={"printed": str, "page": str})
    r = pd.concat([pd.read_csv(f"{OUT}/{f}", sep="\t") for f in ("table1.tsv", "table2_col1.tsv")])
    m = t.merge(r, on=["table", "panel", "column", "statistic"], how="left", validate="1:1")
    assert m.value.notna().all(), "a printed number has no result"
    m["ours"] = m.value.map(lambda v: f"{v:.4f}")
    m["rounds_to_printed"] = [rounds(v, p) for v, p in zip(m.value, m.printed)]
    m["passes_rule"] = [passes(v, p) for v, p in zip(m.value, m.printed)]
    m.drop(columns="value").to_csv(f"{OUT}/comparison.tsv", sep="\t", index=False)
    print(m.drop(columns=["value", "page"]).to_string(index=False))
    a, b = m[m.decides == "main"], m[m.decides == "second"]; c = m[m.decides == "check"]
    L = [f"Main, share row of Table I: {a.passes_rule.sum()} of {len(a)} pass the rule, {a.rounds_to_printed.sum()} of {len(a)} round to the printed digits",
         f"Second, share of Table II column 1: {'rounds' if b.rounds_to_printed.all() else 'DOES NOT ROUND'} to 0.50",
         f"Other numbers: {c.rounds_to_printed.sum()} of {len(c)} round to the printed digits",
         "RESULT: " + ("MATCH" if len(a) == 8 and a.passes_rule.all() else "NO MATCH")]
    open(f"{OUT}/verdict.txt", "w").write("\n".join(L) + "\n"); print("\n".join(L))
    sys.exit(0 if L[-1].endswith(": MATCH") else 1)
