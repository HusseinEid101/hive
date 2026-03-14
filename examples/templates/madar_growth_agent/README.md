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
cd examples/templates
uv run python -m madar_growth_agent validate
uv run python -m madar_growth_agent info
uv run python -m madar_growth_agent run --input '{"market":"Egypt","week_focus":["new cairo"],"language":["ar","en"]}'
```

## Realtime testing loop

```bash
cd examples/templates
uv run python -m madar_growth_agent shell
```

Then paste payload JSONs to test different weekly campaigns in real time.

## Zero-cost note

The template is designed for free/open-source tooling. For truly zero recurring cost, point Hive runtime to a local model (e.g., Ollama) and keep toolchain to free tiers.

## Recipe companion

Use this with:
- `examples/recipes/madar_marketing_sales/README.md`
