"""Agent graph construction for MADAR Growth Agent."""

from framework.graph import EdgeSpec, EdgeCondition, Goal, SuccessCriterion, Constraint
from framework.graph.edge import GraphSpec
from framework.graph.executor import ExecutionResult, GraphExecutor
from framework.runtime.event_bus import EventBus
from framework.runtime.core import Runtime
from framework.llm import LiteLLMProvider
from framework.runner.tool_registry import ToolRegistry

from .config import default_config, metadata
from .nodes import (
    intake_node,
    persona_strategist_node,
    content_engine_node,
    community_growth_node,
    lead_qualifier_node,
    sales_nurturer_node,
    conversion_closer_node,
    reporting_analyst_node,
)

goal = Goal(
    id="madar-zero-cost-growth",
    name="MADAR Zero-Cost Growth Engine",
    description=(
        "Run a multi-agent marketing and sales workflow for MADAR that generates "
        "qualified leads and conversion-ready actions for clients, brokers, and "
        "developers with zero paid software dependencies."
    ),
    success_criteria=[
        SuccessCriterion(
            id="sc-qualified-leads",
            description="Produces qualified weekly leads with persona labels",
            metric="qualified_leads",
            target=">=30",
            weight=0.30,
        ),
        SuccessCriterion(
            id="sc-reply-rate",
            description="Achieves healthy nurture response rate",
            metric="response_rate",
            target=">=20%",
            weight=0.20,
        ),
        SuccessCriterion(
            id="sc-booked-calls",
            description="Schedules broker and developer calls",
            metric="booked_calls",
            target=">=8",
            weight=0.20,
        ),
        SuccessCriterion(
            id="sc-client-pro-intent",
            description="Captures Client Pro upgrade intent",
            metric="client_pro_intent",
            target=">=15%",
            weight=0.15,
        ),
        SuccessCriterion(
            id="sc-report-delivered",
            description="Delivers weekly report with source-attributed metrics",
            metric="report_delivered",
            target="true",
            weight=0.15,
        ),
    ],
    constraints=[
        Constraint(
            id="c-no-paid-ads",
            description="No paid ad spend is allowed in execution.",
            constraint_type="hard",
            category="cost",
        ),
        Constraint(
            id="c-no-paid-saas",
            description="No paid SaaS dependencies in this workflow.",
            constraint_type="hard",
            category="cost",
        ),
        Constraint(
            id="c-no-fabrication",
            description="Never fabricate metrics, leads, or sources.",
            constraint_type="hard",
            category="quality",
        ),
    ],
)

nodes = [
    intake_node,
    persona_strategist_node,
    content_engine_node,
    community_growth_node,
    lead_qualifier_node,
    sales_nurturer_node,
    conversion_closer_node,
    reporting_analyst_node,
]

edges = [
    EdgeSpec(
        id="intake-to-strategy",
        source="intake-orchestrator",
        target="persona-strategist",
        condition=EdgeCondition.ON_SUCCESS,
        priority=1,
    ),
    EdgeSpec(
        id="strategy-to-content",
        source="persona-strategist",
        target="content-engine",
        condition=EdgeCondition.ON_SUCCESS,
        priority=1,
    ),
    EdgeSpec(
        id="content-to-community",
        source="content-engine",
        target="community-growth",
        condition=EdgeCondition.ON_SUCCESS,
        priority=1,
    ),
    EdgeSpec(
        id="community-to-qualifier",
        source="community-growth",
        target="lead-qualifier",
        condition=EdgeCondition.ON_SUCCESS,
        priority=1,
    ),
    EdgeSpec(
        id="qualifier-to-nurturer",
        source="lead-qualifier",
        target="sales-nurturer",
        condition=EdgeCondition.ON_SUCCESS,
        priority=1,
    ),
    EdgeSpec(
        id="nurturer-to-closer",
        source="sales-nurturer",
        target="conversion-closer",
        condition=EdgeCondition.ON_SUCCESS,
        priority=1,
    ),
    EdgeSpec(
        id="closer-to-report",
        source="conversion-closer",
        target="reporting-analyst",
        condition=EdgeCondition.ON_SUCCESS,
        priority=1,
    ),
]


entry_node = "intake-orchestrator"
entry_points = {"start": "intake-orchestrator"}
pause_nodes = ["sales-nurturer", "conversion-closer"]
terminal_nodes = ["reporting-analyst"]


class MadarGrowthAgent:
    """MADAR multi-agent growth pipeline."""

    def __init__(self, config=None):
        self.config = config or default_config
        self.goal = goal
        self.nodes = nodes
        self.edges = edges
        self.entry_node = entry_node
        self.entry_points = entry_points
        self.pause_nodes = pause_nodes
        self.terminal_nodes = terminal_nodes
        self._executor: GraphExecutor | None = None
        self._graph: GraphSpec | None = None
        self._event_bus: EventBus | None = None
        self._tool_registry: ToolRegistry | None = None

    def _build_graph(self) -> GraphSpec:
        return GraphSpec(
            id="madar-growth-agent-graph",
            goal_id=self.goal.id,
            version="1.0.0",
            entry_node=self.entry_node,
            entry_points=self.entry_points,
            terminal_nodes=self.terminal_nodes,
            pause_nodes=self.pause_nodes,
            nodes=self.nodes,
            edges=self.edges,
            default_model=self.config.model,
            max_tokens=self.config.max_tokens,
            loop_config={"max_iterations": 50, "max_tool_calls_per_turn": 20, "max_history_tokens": 32000},
        )

    def _setup(self) -> GraphExecutor:
        from pathlib import Path

        storage_path = Path.home() / ".hive" / "madar_growth_agent"
        storage_path.mkdir(parents=True, exist_ok=True)

        self._event_bus = EventBus()
        self._tool_registry = ToolRegistry()

        mcp_config_path = Path(__file__).parent / "mcp_servers.json"
        if mcp_config_path.exists():
            self._tool_registry.load_mcp_config(mcp_config_path)

        llm = LiteLLMProvider(
            model=self.config.model,
            api_key=self.config.api_key,
            api_base=self.config.api_base,
        )

        tool_executor = self._tool_registry.get_executor()
        tools = list(self._tool_registry.get_tools().values())

        self._graph = self._build_graph()
        runtime = Runtime(storage_path)

        self._executor = GraphExecutor(
            runtime=runtime,
            llm=llm,
            tools=tools,
            tool_executor=tool_executor,
            event_bus=self._event_bus,
            storage_path=storage_path,
            loop_config=self._graph.loop_config,
        )

        return self._executor

    async def run(self, input_data: dict) -> ExecutionResult:
        executor = self._executor or self._setup()
        return await executor.execute_graph(self._build_graph(), goal, input_data)

    async def start(self):
        if self._executor is None:
            self._setup()

    async def stop(self):
        if self._executor:
            await self._executor.shutdown()
            self._executor = None

    async def trigger_and_wait(self, entry_point: str, payload: dict, timeout_seconds: int = 300):
        if not self._executor:
            self._setup()

        return await self._executor.execute_graph(
            self._build_graph(),
            goal,
            payload,
            entry_point=entry_point,
            timeout_seconds=timeout_seconds,
        )

    def info(self) -> dict:
        return {
            "name": metadata.name,
            "version": metadata.version,
            "description": metadata.description,
            "nodes": [n.id for n in nodes],
            "client_facing_nodes": [n.id for n in nodes if n.client_facing],
            "entry_node": entry_node,
            "terminal_nodes": terminal_nodes,
        }

    def validate(self) -> dict:
        errors = []
        warnings = []

        node_ids = {n.id for n in nodes}
        if entry_node not in node_ids:
            errors.append(f"entry node '{entry_node}' not found in nodes")

        for edge in edges:
            if edge.source not in node_ids:
                errors.append(f"edge source '{edge.source}' not found")
            if edge.target not in node_ids:
                errors.append(f"edge target '{edge.target}' not found")

        for terminal in terminal_nodes:
            if terminal not in node_ids:
                errors.append(f"terminal node '{terminal}' not found")

        if not terminal_nodes:
            warnings.append("No terminal nodes defined")

        return {"valid": len(errors) == 0, "errors": errors, "warnings": warnings}


default_agent = MadarGrowthAgent()
