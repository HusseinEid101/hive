#!/usr/bin/env bash
set -euo pipefail

HIVE_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$HIVE_ROOT"

if [ -x "./quickstart.sh" ]; then
  echo "Running Hive quickstart to install framework/tool dependencies..."
  ./quickstart.sh
else
  echo "quickstart.sh not found in $HIVE_ROOT"
  exit 1
fi

PYTHON_BIN="$HIVE_ROOT/core/.venv/bin/python"
if [ -x "$PYTHON_BIN" ]; then
  echo "Installing pydantic into Hive core virtualenv..."
  "$PYTHON_BIN" -m pip install pydantic
else
  echo "core/.venv python not found; falling back to system python"
  python3 -m pip install pydantic || python -m pip install pydantic
fi

echo "Bootstrap complete (including pydantic). You can now run Project Alpha scripts."
