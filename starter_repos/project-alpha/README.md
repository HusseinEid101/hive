# Project Alpha

Project Alpha is a GitHub-ready MADAR multi-agent growth system.

It includes:
- `madar_growth_agent/` runnable Hive agent package
- `recipes/madar_marketing_sales.md` detailed system recipe
- `sample_input.json` for immediate test runs
- `scripts/create_github_repo.sh` to initialize and push a new repo named **Project Alpha**

## Prerequisites

- Python 3.11+
- `uv`
- A configured Hive environment (run from the Hive repo root where framework/tools are available)

## Bootstrap environment (first time)

```bash
cd starter_repos/project-alpha
./scripts/bootstrap_hive_env.sh
# or only install pydantic:
./scripts/install_pydantic.sh
```

## Run now (realtime)

```bash
cd starter_repos/project-alpha
./scripts/run_realtime.sh
```

## Non-interactive run

```bash
cd starter_repos/project-alpha
./scripts/run_once.sh
```

## Validate structure

```bash
cd starter_repos/project-alpha
./scripts/validate_local.sh
```

## Create GitHub repository (Project Alpha)

```bash
cd starter_repos/project-alpha
./scripts/create_github_repo.sh
```

This script creates a local git repo and, if GitHub CLI is available/authenticated, creates and pushes to a GitHub repository called `Project-Alpha`.


## Notes

- `pydantic` is installed by bootstrap so CLI imports resolve correctly.
- If `gh` is not installed, use the manual push steps printed by `create_github_repo.sh`.
