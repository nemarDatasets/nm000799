#!/usr/bin/env bash
# Re-run the BIDS conversion of figshare_12383639 from sourcedata/figshare_12383639/ (converter commit 6c6895473c).
# The release files are not part of this copy: download figshare 12383639 version 3 into sourcedata/figshare_12383639/ first.
# usage: bash code/conversion/run.sh <deposit root (this dataset)> <new output dir> [work dir]
# Needs python 3.12 with code/conversion/requirements.txt. The converter reads the census record of the release
# (code/conversion/inputs/); reproduce.py points it at sourcedata/figshare_12383639/ instead of the campaign path
# (<PATH_TO_DATA>). Archives are staged (extracted) into the work dir. Output is a new BIDS tree; compare with this one.
set -euo pipefail
ROOT=$(cd "$1" && pwd); OUT=$2; WORK=${3:-$(mktemp -d)}
HERE=$ROOT/code/conversion
cd "$HERE/scripts"
python "$HERE/reproduce.py" --id figshare_12383639 --source "$ROOT/sourcedata/figshare_12383639" --inputs "$HERE/inputs" \
  --out "$OUT" --work "$WORK" --config "fnirs_bids/configs/figshare_12383639.json" --commit 6c6895473c
