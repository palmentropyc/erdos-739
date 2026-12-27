#!/bin/sh
# The theorem is proved by hand in PROOF.md. This only runs a sanity check of the construction in Lemma 2.
set -e
cd "$(dirname "$0")"
mkdir -p logs
python3 -I check_copy_lemma.py > logs/check_copy_lemma.txt || { cat logs/check_copy_lemma.txt; exit 1; }
cat logs/check_copy_lemma.txt
