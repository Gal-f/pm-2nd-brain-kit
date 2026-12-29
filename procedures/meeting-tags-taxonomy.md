---
title: "Meeting Tags Taxonomy"
type: procedure
updated: "2026-12-25"
tags: []
summary: "The controlled tag list: one Meeting Type tag plus Product, Domain Knowledge, Topic and Output tags, with guidance on when to use each."
---

# Meeting Tags Taxonomy

A tagging system for meeting notes. Each meeting gets **one** Meeting Type tag and any number of tags from the other dimensions.

This is also the controlled vocabulary for **all other knowledge files** (strategy, insights, product and domain knowledge). Documents that are not meeting notes use the Product, Domain Knowledge, Topic and Output dimensions and skip Meeting Type. No tag may be used in any document unless it is listed here first. The one exception is people tags: a person's first name in lowercase, as it appears in `reference/people.md`.

The Product and Domain Knowledge tables start empty. `/setup-brain` fills them.

---

## Meeting Type
*Pick exactly one.*

| Tag | When to use |
| --- | --- |
| `demo` | Product walkthrough or demonstration |
| `onboarding` | Knowledge transfer / learning session |
| `strategy` | Business or product direction, high-level decision-making |
| `feature-sync` | Feature-level planning, review, or grooming |
| `architecture` | Technical architecture decisions |
| `customer-session` | Working session run with a customer: discovery, a scenario walkthrough, or a product demo run for or with them (as opposed to an internal architecture or feature-sync meeting) |
| `prep-debrief` | Internal session whose purpose is to prepare someone for an upcoming meeting (account context, posture, objectives) or report back on one that already happened — as opposed to a meeting that itself makes product/feature/strategy decisions. Use `onboarding` instead if the content is durable knowledge transfer rather than context for one specific upcoming/past meeting; use `strategy` or `feature-sync` instead if the meeting's main content is decisions made there, even if it also sets up a later customer call |
| `one-on-one` | Manager-style 1:1: two people on workload, priorities, feedback, growth or personal matters rather than on one piece of product work. Use the work's own type (`feature-sync`, `strategy`, `prep-debrief`, …) instead when a two-person meeting is really a working session |
| `talk` | A talk, lecture, webinar or conference session: one or more presenters and an audience, no decisions or action items expected (summarise the argument, the examples and the Q&A; `strategy`/`onboarding` are for meetings that decide or transfer knowledge inside the team) |

---

## Product
*All that apply. Use when a product is a main subject of the meeting, not only mentioned in passing.*

| Tag | Product |
| --- | --- |

---

## Domain Knowledge
*For meetings that teach something about your domain or your product model, worth coming back to.*

| Tag | Covers |
| --- | --- |

---

## Topic
*Functional area or theme discussed. A meeting can have several.*

### AI and architecture
| Tag | Covers |
| --- | --- |
| `ai-features` | Overview or deep-dive of AI capabilities across your product |
| `ai-agents` | Agentic capabilities, agent design |
| `agentic-architecture` | Orchestrator design, agent infrastructure, scalability |
| `mcp` | MCP servers and tools, external API exposure |
| `prompt-engineering` | Prompt tuning, system/user prompt design, output formatting |
| `agent-eval` | LLM/agent evaluation — regression testing, eval datasets, evaluators, LLM-as-judge, observability tooling |
| `internal-ai-adoption` | The team's own use of AI tooling (workflows, skills, sharing prompting techniques, internal enablement), as opposed to AI in the product you build |
| `ai-governance` | Policy and compliance *around* your product's AI rather than its capabilities: which LLM vendors/models are permitted, regional and data-residency constraints on AI processing, what your company commits to customers (terms, contracts, AI questionnaires), privacy and AI regulation, and the legal side of AI decisions |

### Product and planning
| Tag | Covers |
| --- | --- |
| `product-strategy` | Positioning, long-term direction, strategic bets |
| `planning` | Sprint planning, grooming, quarterly scoping |
| `roadmap` | Roadmap items, release planning |
| `sprint` | Sprint-specific discussion or retrospective |
| `ux-design` | UX patterns, UI flows, user experience decisions |
| `poc` | Proof-of-concept work, technical research spikes |
| `customer-research` | Customer interviews, user research synthesis, discovery sessions, and feedback gathered from customers or prospects to inform product decisions |
| `discovery` | Problem discovery, opportunity assessment, validating an idea before building it |
| `requirements` | Specs, user stories, acceptance criteria, scope decisions |
| `metrics` | KPIs, analytics, dashboards, how success is measured |
| `experiments` | A/B tests, pilots, beta programmes and what they showed |
| `launch` | Release readiness, rollout plans, launch reviews |
| `quality` | Bugs, incidents, reliability, performance, technical debt |
| `customer-feedback` | Support tickets, complaints, requests and reviews from existing customers |
| `stakeholders` | Alignment with leadership and other teams, status updates, escalations |
| `team-process` | Ways of working, roles, hiring, retrospectives across the team |

### Go-to-market and business
| Tag | Covers |
| --- | --- |
| `partners` | Services and integration partnerships, partner ecosystem |
| `business-models` | Pricing, packaging, referral and reseller models |
| `channel-strategy` | Direct vs. indirect sales strategy |
| `competition` | Competitive positioning, competitor analysis |
| `buyer-personas` | ICP, decision makers, influencers, budget owners |
| `churn-retention` | Renewal, churn and recurring engagement |
| `pricing` | Price points, plans, discounts, willingness to pay |
| `marketing` | Messaging, campaigns, content, events |
| `sales-enablement` | Demos, sales materials, deal support, objections heard in deals |
| `customer-success` | Onboarding of customers, adoption, account health |
| `legal-compliance` | Regulation, privacy, security reviews, contracts |
| `operations` | Internal operations, tooling, budgets, vendors |

---

## Output
*What the meeting produced or surfaced. Can be multiple.*

| Tag | When to use |
| --- | --- |
| `decisions` | Key decisions were made and documented |
| `action-items` | Tasks were assigned to specific people |
| `blockers` | Issues or blockers were surfaced |
| `domain-learning` | Content worth revisiting as reference material |
