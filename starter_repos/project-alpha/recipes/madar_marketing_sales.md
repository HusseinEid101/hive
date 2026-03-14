# Recipe: MADAR Zero-Cost Marketing & Sales Multi-Agent System

Design a multi-agent system for the MADAR community platform that drives acquisition, qualification, nurture, and conversion for Clients, Brokers, and Developers with **$0 software cost**.

## Why

MADAR has multiple audience types and monetization tiers (Client Standard/Pro, Broker, Developer). A single-agent flow will miss role-specific messaging, lead quality differences, and community growth loops. This recipe splits responsibilities into specialized agents and enforces a no-paid-tools operating model.

## Non-Negotiable Constraints (Cost = $0)

1. Use only free/open-source tooling and free API tiers.
2. No paid ad network spend in this workflow (organic + referral only).
3. No dependency on proprietary paid CRM or email suites.
4. Prefer local storage + spreadsheets + self-hosted services.
5. Every outbound action must be traceable and reversible.

## Target Outcomes

- Increase weekly qualified leads across all three personas.
- Route leads into correct funnel: Client, Broker, Developer.
- Improve conversion to key actions:
  - Client: sign-up and Pro upgrade interest
  - Broker: partner onboarding call
  - Developer: catalogue onboarding + enterprise lead management demo
- Build an organic growth loop via communities, educational content, and referral prompts.

## Free Stack (Suggested)

| Layer | Free option |
|---|---|
| LLM | Local model (Ollama) or free provider tier via LiteLLM |
| Lead store | SQLite / PostgreSQL local |
| Workflow memory | Hive runtime storage + JSON snapshots |
| Email | Gmail MCP free account quota |
| Calendar | Google Calendar free tier |
| Social listening | Web search + Reddit + public community pages |
| CRM-like board | Google Sheets / Notion free tier |
| Analytics | PostHog self-hosted / Matomo self-hosted / CSV exports |
| Notifications | Discord webhook / Slack free tier |

## Multi-Agent Architecture

```
intake-orchestrator
  ├─> persona-strategist
  ├─> content-engine
  ├─> community-growth
  ├─> lead-qualifier
  ├─> sales-nurturer
  ├─> conversion-closer
  └─> reporting-analyst
```

## Agent Roles

### 1) Intake Orchestrator (entry)
**Purpose:** Normalize campaign input and global constraints.

- Inputs: campaign dates, region focus, inventory themes, funnel priorities
- Outputs: normalized_campaign_brief
- Tools: `save_data`, `load_data`

**System prompt focus:**
- Enforce MADAR persona split (Client/Broker/Developer)
- Reject tasks that imply paid ads or paid SaaS requirements
- Produce explicit weekly goals and KPI targets

---

### 2) Persona Strategist
**Purpose:** Generate role-specific messaging, hooks, and objections map.

- Inputs: normalized_campaign_brief, PRD context
- Outputs: persona_playbooks
- Tools: `save_data`, `load_data`, `web_search`

**Must produce per persona:**
- Core pain points
- Offer framing
- 3 organic hooks
- Objection handling scripts
- CTA ladder (soft -> hard conversion)

---

### 3) Content Engine
**Purpose:** Produce multilingual, role-aware content for feed/blog/community.

- Inputs: persona_playbooks, weekly themes
- Outputs: content_calendar, content_assets
- Tools: `save_data`, `load_data`

**Artifacts:**
- Daily short-form post drafts
- 2 weekly long-form thought leadership posts
- 1 weekly broker-focused enablement post
- 1 weekly developer success case angle
- In-app community prompts and polls

---

### 4) Community Growth Agent
**Purpose:** Execute organic discovery and referral loops.

- Inputs: content_assets
- Outputs: community_actions, referral_candidates
- Tools: `web_search`, `web_scrape`, `save_data`

**Tactics (free):**
- Find relevant public communities and conversation threads
- Suggest compliant non-spam responses
- Trigger referral asks after positive engagement signals

---

### 5) Lead Qualifier Agent
**Purpose:** Score and segment inbound leads without paid enrichment tools.

- Inputs: inbound_leads, engagement_events
- Outputs: qualified_leads, lead_scores
- Tools: `save_data`, `load_data`

**Scoring dimensions:**
- Persona fit
- Purchase/intent signals
- Activity recency
- Trust/compliance checks

**Segments:**
- Hot now
- Nurture
- Not fit / low trust

---

### 6) Sales Nurturer Agent
**Purpose:** Build personalized nurture tracks and follow-up actions.

- Inputs: qualified_leads, persona_playbooks
- Outputs: outreach_queue
- Tools: `gmail_send_email`, `calendar_create_event`, `save_data`

**Per segment behavior:**
- Hot now: short path to call/demo
- Nurture: educational drip + social proof
- Broker/Developer: partnership deck request and onboarding checklist

---

### 7) Conversion Closer Agent (client-facing)
**Purpose:** Prepare final conversion packages and next-step scheduling.

- Inputs: outreach_queue responses, objections
- Outputs: conversion_packets, booked_calls
- Tools: `gmail_send_email`, `calendar_create_event`, `save_data`

**Conversion packet examples:**
- Client Pro value summary + ad-mute benefits
- Broker tier ROI narrative + lead management value
- Developer enterprise onboarding workflow + catalogue control value

---

### 8) Reporting Analyst (client-facing)
**Purpose:** Publish weekly marketing/sales scorecard.

- Inputs: lead_scores, outreach outcomes, conversion events
- Outputs: weekly_report_html, kpi_snapshot
- Tools: `load_data`, `save_data`, `serve_file`

**KPIs:**
- New leads by persona
- Qualification rate
- Reply rate
- Meeting-booked rate
- Conversion intent rate by tier
- Top community/content drivers

## Edge Logic

1. `intake-orchestrator -> persona-strategist` on success
2. `persona-strategist -> content-engine` on success
3. `content-engine -> community-growth` on success
4. `community-growth -> lead-qualifier` on success
5. `lead-qualifier -> sales-nurturer` when qualified leads exist
6. `sales-nurturer -> conversion-closer` when replies indicate intent
7. `sales-nurturer -> content-engine` when objections indicate content gap
8. `conversion-closer -> reporting-analyst` on success
9. `reporting-analyst -> intake-orchestrator` weekly loop with recommendations

## Human-in-the-Loop Gates

Add pause nodes before:
- Any bulk outbound messages
- Any claim involving ROI percentages
- Any escalation involving blocked/suspicious users

## Suggested Goal & Success Criteria

- **Goal:** Generate sustainable, organic growth and qualified pipeline for MADAR across Client, Broker, and Developer segments at zero software cost.

### Example Success Criteria

1. ≥ 30 qualified weekly leads with persona labels.
2. ≥ 20% response rate on nurture outreach.
3. ≥ 8 booked calls/week from Broker + Developer tracks.
4. ≥ 15% Client Pro upgrade intent among engaged Standard users.
5. 100% source-attributed reporting with no fabricated data.

### Example Constraints

- Hard: No paid ads, no paid SaaS dependencies.
- Hard: No fabricated lead data or engagement metrics.
- Soft: Default to Arabic + English content variants when possible.

## Quick Build Steps in Hive

1. Copy a template from `examples/templates/` into `exports/madar_growth_agent`.
2. Translate the eight roles above into `NodeSpec` definitions.
3. Encode edge logic and HITL pause nodes in `agent.py`.
4. Wire only free tools in `mcp_servers.json`.
5. Run `validate`, then execute a weekly dry-run with sample leads.

## Sample Input

```json
{
  "market": "Egypt",
  "week_focus": ["new cairo", "north coast"],
  "priority_personas": ["client_standard", "broker", "developer"],
  "language": ["ar", "en"],
  "weekly_targets": {
    "qualified_leads": 30,
    "booked_calls": 8
  }
}
```

## Sample Output Snapshot

```json
{
  "qualified_leads": 34,
  "by_persona": {
    "client_standard": 18,
    "broker": 9,
    "developer": 7
  },
  "reply_rate": 0.24,
  "booked_calls": 10,
  "conversion_intent": {
    "client_pro": 0.17,
    "broker_tier": 0.22,
    "developer_tier": 0.19
  }
}
```
