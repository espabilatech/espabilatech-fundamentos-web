#!/usr/bin/env bash
set -euo pipefail
python3 -m unittest discover -s tests -v
test -s site/styles.css
