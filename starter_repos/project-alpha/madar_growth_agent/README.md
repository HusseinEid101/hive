# MADAR Growth Agent (Template)

Runnable multi-agent template for MADAR marketing + sales operations with a **zero-cost stack**.

## What this template includes

- 8-node multi-agent pipeline:
  `intake-orchestrator -> persona-strategist -> content-engine -> community-growth -> lead-qualifier -> sales-nurturer -> conversion-closer -> reporting-analyst`
- Constraints enforcing no paid ads / no paid SaaS.
- Weekly KPI report output (`madar_weekly_report.html`).
- CLI commands for `run`, `validate`, `info`, and `shell`.

## Quick run

```bash
cd starter_repos/project-alpha
./scripts/validate_local.sh
python -m madar_growth_agent info
python -m madar_growth_agent run --input '{"market":"Egypt","week_focus":["new cairo"],"language":["ar","en"]}'
```

## Realtime testing loop

```bash
cd starter_repos/project-alpha
./scripts/run_realtime.sh
```

Then paste payload JSONs to test different weekly campaigns in real time.

## Zero-cost note

The template is designed for free/open-source tooling. For truly zero recurring cost, point Hive runtime to a local model (e.g., Ollama) and keep toolchain to free tiers.

## Recipe companion

Use this with:
- `recipes/madar_marketing_sales.md`
