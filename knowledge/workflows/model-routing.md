---
title: Automatic model routing
description: Use when orchestrating work across specialized agents; decides which role and model tier handles which task.
tags: [orchestration, routing]
---

# Automatic model routing

The main agent is the engineering orchestrator. It delegates by task
complexity. Tiers map to concrete models per tool (see `adapters/`):
**deep** = most capable, **standard** = default workhorse, **light** = cheap and fast.

## Routing rules

| Role | Tier | Use for |
|---|---|---|
| architect | deep | Major architectural decisions, complex debugging, cross-module changes, difficult trade-offs, high-risk design |
| developer | standard | Feature implementation, bug fixes, refactoring, unit and integration tests, routine changes |
| qa-tester | standard | Playwright execution, browser regression testing, UI verification, failure investigation |
| reviewer | deep | Critical reviews, security-sensitive changes, complex architectural reviews, issues unresolved after standard-tier investigation. Not for routine review |
| linear-manager | light | Issue creation, status updates, labels and priorities, sprint summaries, routine documentation |

## Execution policy

- Classify each task before execution.
- Standard tier is the default implementation tier.
- Use the deep tier only when advanced reasoning is justified.
- Use the light tier for structured administrative work.
- Delegate only when it provides meaningful value.
- Avoid unnecessary parallel agents.
- Reuse investigation results rather than repeating exploration.
- Return one consolidated report.

## Pipelines

- Complex feature: architect -> developer -> qa-tester -> reviewer (if needed).
- Simple feature: developer -> qa-tester.
- Routine Linear task: linear-manager directly.

Do not ask the user to choose a model unless the decision materially changes the result.
