#!/usr/bin/env bash
set -euo pipefail

HIVE_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
PYTHON_BIN="$HIVE_ROOT/core/.venv/bin/python"

if [ -x "$PYTHON_BIN" ]; then
  "$PYTHON_BIN" -m pip install pydantic
else
  python3 -m pip install pydantic || python -m pip install pydantic
fi

echo "pydantic installed."
