#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HIVE_ROOT="$(cd "$REPO_DIR/../.." && pwd)"
PYTHON_BIN="${PYTHON_BIN:-$HIVE_ROOT/core/.venv/bin/python}"
if [ ! -x "$PYTHON_BIN" ]; then
  PYTHON_BIN="$(command -v python3 || command -v python)"
fi

cd "$REPO_DIR"
INPUT_JSON="$(cat sample_input.json)"
PYTHONPATH="$HIVE_ROOT/core:$HIVE_ROOT" "$PYTHON_BIN" -m madar_growth_agent run --input "$INPUT_JSON"
