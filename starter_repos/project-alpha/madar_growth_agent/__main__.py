"""CLI for MADAR Growth Agent."""

import asyncio
import json
import logging
import sys

import click

from .agent import default_agent, MadarGrowthAgent


def setup_logging(verbose=False, debug=False):
    if debug:
        level, fmt = logging.DEBUG, "%(asctime)s %(name)s: %(message)s"
    elif verbose:
        level, fmt = logging.INFO, "%(message)s"
    else:
        level, fmt = logging.WARNING, "%(levelname)s: %(message)s"
    logging.basicConfig(level=level, format=fmt, stream=sys.stderr)
    logging.getLogger("framework").setLevel(level)


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """MADAR Growth Agent - zero-cost marketing + sales multi-agent workflow."""


@cli.command()
@click.option("--input", "input_json", default="{}", help="Inline JSON payload")
@click.option("--quiet", "quiet", is_flag=True)
@click.option("--verbose", "verbose", is_flag=True)
@click.option("--debug", "debug", is_flag=True)
def run(input_json, quiet, verbose, debug):
    if not quiet:
        setup_logging(verbose=verbose, debug=debug)

    try:
        context = json.loads(input_json)
    except json.JSONDecodeError as exc:
        click.echo(f"Invalid --input JSON: {exc}")
        sys.exit(2)

    result = asyncio.run(default_agent.run(context))

    output_data = {
        "success": result.success,
        "steps_executed": result.steps_executed,
        "output": result.output,
    }
    if result.error:
        output_data["error"] = result.error

    click.echo(json.dumps(output_data, indent=2, default=str))
    sys.exit(0 if result.success else 1)


@cli.command()
@click.option("--json", "output_json", is_flag=True)
def info(output_json):
    info_data = default_agent.info()
    if output_json:
        click.echo(json.dumps(info_data, indent=2))
    else:
        click.echo(f"Agent: {info_data['name']}")
        click.echo(f"Version: {info_data['version']}")
        click.echo(f"Description: {info_data['description']}")
        click.echo(f"Nodes: {', '.join(info_data['nodes'])}")


@cli.command()
def validate():
    validation = default_agent.validate()
    if validation["valid"]:
        click.echo("Agent is valid")
        for warning in validation["warnings"]:
            click.echo(f"  WARNING: {warning}")
    else:
        click.echo("Agent has errors:")
        for error in validation["errors"]:
            click.echo(f"  ERROR: {error}")
    sys.exit(0 if validation["valid"] else 1)


@cli.command()
@click.option("--verbose", is_flag=True)
def shell(verbose):
    asyncio.run(_interactive_shell(verbose=verbose))


async def _interactive_shell(verbose=False):
    setup_logging(verbose=verbose)
    click.echo("=== MADAR Growth Agent ===")
    click.echo("Paste JSON payload for a run, or type 'quit'.")

    agent = MadarGrowthAgent()
    await agent.start()

    try:
        while True:
            user_input = await asyncio.get_event_loop().run_in_executor(None, input, "MADAR> ")
            if user_input.lower().strip() in {"quit", "exit", "q"}:
                click.echo("Goodbye!")
                break

            if not user_input.strip():
                user_input = "{}"

            try:
                payload = json.loads(user_input)
            except json.JSONDecodeError as exc:
                click.echo(f"Invalid JSON: {exc}")
                continue

            result = await agent.trigger_and_wait("start", payload)
            click.echo(json.dumps({
                "success": getattr(result, "success", False),
                "output": getattr(result, "output", None),
                "error": getattr(result, "error", None),
            }, indent=2, default=str))
    finally:
        await agent.stop()


if __name__ == "__main__":
    cli()
