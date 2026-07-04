#!/bin/bash

set -euo pipefail

python -m pip install --quiet --no-cache-dir \
    pytest==8.4.1 \
    pytest-json-ctrf==0.3.5

pytest /tests/test_outputs.py -rA