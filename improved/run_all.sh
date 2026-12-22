#!/bin/sh
# Usage: sh run_all.sh [folder of the authors' unpacked package]
set -e
here=$(cd "$(dirname "$0")" && pwd)
pkg=${1:-$here/inputs/package}
export OUT559=${OUT559:-$here/out}
mkdir -p "$OUT559"
python3 "$here/code/make_targets.py"
python3 "$here/code/01_sumstats.py" "$pkg"
python3 "$here/code/02_table1.py" "$pkg"
python3 "$here/code/03_table2_col1.py" "$pkg"
python3 "$here/code/04_compare.py"
