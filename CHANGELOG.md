# Changelog

## 0.3.0
- Roles rewritten to agent-prompt best practices: clearer "Use for" descriptions,
  explicit boundaries, and a structured report for each role.
- Roles now defer to the testing-discipline, pr-review and tracker-status-sync workflows
  (removes conflicting "run test suites" guidance).
- architect is now read-only; reviewer posts to PRs only when asked.

## 0.2.0
- Workflows: pr-review, pr-author-followup, tracker-status-sync, testing-discipline
  (promoted from personal memory rules, made project-agnostic).
- Claude adapter now ships workflows as skills (`skills/<name>/SKILL.md`).

## 0.1.0
- Initial layout: neutral `knowledge/` source, Claude Code adapter, build script.
- Roles: architect, developer, qa-tester, reviewer, linear-manager.
- Workflow: model routing.
