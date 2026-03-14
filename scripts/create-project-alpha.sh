#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET_DIR="${1:-$ROOT_DIR/starter_repos/project-alpha}"
FORCE="${FORCE:-0}"

TEMPLATE_DIR="$ROOT_DIR/examples/templates/madar_growth_agent"
RECIPE_FILE="$ROOT_DIR/examples/recipes/madar_marketing_sales/README.md"

if [ ! -d "$TEMPLATE_DIR" ]; then
  echo "Missing template: $TEMPLATE_DIR"
  echo "This repository checkout does not contain MADAR template files yet."
  exit 1
fi

if [ ! -f "$RECIPE_FILE" ]; then
  echo "Missing recipe: $RECIPE_FILE"
  echo "This repository checkout does not contain MADAR recipe files yet."
  exit 1
fi

if [ -e "$TARGET_DIR" ] && [ "$FORCE" != "1" ]; then
  echo "Target already exists: $TARGET_DIR"
  echo "Set FORCE=1 to overwrite."
  exit 1
fi

if [ -e "$TARGET_DIR" ] && [ "$FORCE" = "1" ]; then
  rm -rf "$TARGET_DIR"
fi

mkdir -p "$TARGET_DIR/madar_growth_agent" "$TARGET_DIR/recipes" "$TARGET_DIR/scripts"
cp -r "$TEMPLATE_DIR"/* "$TARGET_DIR/madar_growth_agent/"
cp "$ROOT_DIR/starter_repos/project-alpha/.gitignore" "$TARGET_DIR/.gitignore"
cp "$ROOT_DIR/starter_repos/project-alpha/sample_input.json" "$TARGET_DIR/sample_input.json"
cp "$ROOT_DIR/starter_repos/project-alpha/mcp_servers.json" "$TARGET_DIR/mcp_servers.json"
cp "$RECIPE_FILE" "$TARGET_DIR/recipes/madar_marketing_sales.md"
cp "$ROOT_DIR/starter_repos/project-alpha/README.md" "$TARGET_DIR/README.md"
cp "$ROOT_DIR/starter_repos/project-alpha/scripts/"*.sh "$TARGET_DIR/scripts/"
chmod +x "$TARGET_DIR/scripts/"*.sh

echo "Project Alpha created at: $TARGET_DIR"
echo "Next steps:"
echo "  cd $TARGET_DIR"
echo "  ./scripts/bootstrap_hive_env.sh"
echo "  ./scripts/validate_local.sh"
echo "  ./scripts/run_realtime.sh"
