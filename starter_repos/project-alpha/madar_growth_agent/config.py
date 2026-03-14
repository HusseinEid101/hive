"""Runtime configuration for MADAR Growth Agent."""

from dataclasses import dataclass

from framework.config import RuntimeConfig

default_config = RuntimeConfig()


@dataclass
class AgentMetadata:
    name: str = "MADAR Growth Agent"
    version: str = "1.0.0"
    description: str = (
        "Zero-cost multi-agent marketing and sales pipeline for MADAR "
        "across Client, Broker, and Developer personas."
    )
    intro_message: str = (
        "Hi! I'm your MADAR Growth Agent. I can run a zero-cost weekly growth cycle "
        "for marketing + sales and generate a KPI report."
    )


metadata = AgentMetadata()
