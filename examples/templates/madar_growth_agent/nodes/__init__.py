"""Node definitions for MADAR Growth Agent."""

from framework.graph import NodeSpec

intake_node = NodeSpec(
    id="intake-orchestrator",
    name="Intake Orchestrator",
    description="Collect campaign goals and enforce zero-cost constraints.",
    node_type="event_loop",
    client_facing=True,
    input_keys=[],
    output_keys=["normalized_campaign_brief"],
    system_prompt="""\
You are MADAR intake orchestration.
Collect campaign inputs (market, focus areas, language, weekly targets) and normalize them.
Strictly enforce: no paid ads, no paid SaaS, free/open-source stack only.
If details are missing, ask the user once with ask_user().
Then set_output("normalized_campaign_brief", <JSON string with normalized fields and weekly KPI targets>).
""",
    tools=[],
)

persona_strategist_node = NodeSpec(
    id="persona-strategist",
    name="Persona Strategist",
    description="Create messaging playbooks for Client, Broker, and Developer personas.",
    node_type="event_loop",
    input_keys=["normalized_campaign_brief"],
    output_keys=["persona_playbooks"],
    system_prompt="""\
Build persona playbooks for MADAR:
- client_standard/client_pro
- broker
- developer
For each: pains, offer framing, top hooks, objections, CTA ladder.
Then set_output("persona_playbooks", <JSON string>).
""",
    tools=["save_data"],
)

content_engine_node = NodeSpec(
    id="content-engine",
    name="Content Engine",
    description="Generate weekly multilingual content calendar and content assets.",
    node_type="event_loop",
    input_keys=["persona_playbooks", "normalized_campaign_brief"],
    output_keys=["content_calendar", "content_assets"],
    system_prompt="""\
Create a weekly content plan for MADAR with Arabic and English variants when possible.
Outputs:
- content_calendar: daily short form + weekly long form slots
- content_assets: message drafts by persona
Use actionable and non-spam language.
Call set_output for both keys as JSON strings.
""",
    tools=["save_data"],
)

community_growth_node = NodeSpec(
    id="community-growth",
    name="Community Growth",
    description="Plan organic outreach and referral actions from content assets.",
    node_type="event_loop",
    input_keys=["content_assets"],
    output_keys=["community_actions", "referral_candidates"],
    system_prompt="""\
Design free organic community actions from content assets.
Return:
- community_actions: channels, posting cadence, engagement actions
- referral_candidates: users/cohorts to invite after positive engagement
No paid channels allowed.
Set both outputs as JSON strings.
""",
    tools=["save_data"],
)

lead_qualifier_node = NodeSpec(
    id="lead-qualifier",
    name="Lead Qualifier",
    description="Score inbound leads using persona fit and intent signals.",
    node_type="event_loop",
    input_keys=["community_actions", "normalized_campaign_brief"],
    output_keys=["lead_scores", "qualified_leads"],
    system_prompt="""\
Create a simple lead scoring model without paid enrichment.
Include dimensions: persona fit, intent, recency, trust/compliance.
Produce:
- lead_scores
- qualified_leads segmented into hot_now, nurture, low_fit
Set both outputs as JSON strings.
""",
    tools=["save_data", "load_data"],
)

sales_nurturer_node = NodeSpec(
    id="sales-nurturer",
    name="Sales Nurturer",
    description="Generate persona-specific outreach queue and follow-up plan.",
    node_type="event_loop",
    input_keys=["qualified_leads", "persona_playbooks"],
    output_keys=["outreach_queue"],
    system_prompt="""\
Build outreach_queue for MADAR leads:
- hot_now -> short path to call/demo
- nurture -> educational sequence
- broker/developer -> partnership and onboarding sequence
Keep all outreach compliant and traceable.
Set output as JSON string.
""",
    tools=["save_data"],
)

conversion_closer_node = NodeSpec(
    id="conversion-closer",
    name="Conversion Closer",
    description="Prepare conversion packets and call-booking recommendations.",
    node_type="event_loop",
    client_facing=True,
    input_keys=["outreach_queue", "qualified_leads"],
    output_keys=["conversion_packets", "booked_calls"],
    system_prompt="""\
Create conversion packets for each persona:
- client_pro value summary
- broker tier ROI narrative
- developer enterprise onboarding value
Also prepare booked_calls recommendations for next week.
Set both outputs as JSON strings.
""",
    tools=["save_data"],
)

reporting_analyst_node = NodeSpec(
    id="reporting-analyst",
    name="Reporting Analyst",
    description="Produce weekly KPI report and deliver an HTML scorecard.",
    node_type="event_loop",
    client_facing=True,
    input_keys=["lead_scores", "qualified_leads", "booked_calls", "conversion_packets"],
    output_keys=["kpi_snapshot", "weekly_report_file"],
    system_prompt="""\
Create a weekly KPI snapshot with:
- leads by persona
- qualification rate
- outreach response proxy
- booked calls
- conversion intent by tier
Then generate a concise HTML report and save_data("madar_weekly_report.html", ...).
Serve to user via serve_file_to_user(filename="madar_weekly_report.html", label="MADAR Weekly Growth Report", open_in_browser=true).
Finally set:
- set_output("kpi_snapshot", <JSON string>)
- set_output("weekly_report_file", "madar_weekly_report.html")
""",
    tools=["save_data", "serve_file_to_user"],
)

__all__ = [
    "intake_node",
    "persona_strategist_node",
    "content_engine_node",
    "community_growth_node",
    "lead_qualifier_node",
    "sales_nurturer_node",
    "conversion_closer_node",
    "reporting_analyst_node",
]
