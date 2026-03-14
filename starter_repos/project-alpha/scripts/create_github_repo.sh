#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_DIR"

if [ ! -d .git ]; then
  git init
  git add .
  git commit -m "Initial Project Alpha: MADAR growth agent + recipes"
fi

if command -v gh >/dev/null 2>&1; then
  if ! git remote get-url origin >/dev/null 2>&1; then
    gh repo create Project-Alpha --public --source=. --remote=origin --push
  else
    git branch -M main
    git push -u origin main
  fi
  echo "GitHub repository ready: Project-Alpha"
else
  echo "gh CLI not installed. Manual steps:"
  echo "1) Create GitHub repo named Project-Alpha"
  echo "2) git remote add origin git@github.com:<user>/Project-Alpha.git"
  echo "3) git branch -M main && git push -u origin main"
fi
