---
title: Pull request review
description: Use when asked to review a pull request; covers verdict, inline comments, tone and what to check.
tags: [review, github]
---

# Pull request review

## Verdict

- **Request changes** only for critical issues.
- **Comment** otherwise.
- **Approve** when the PR is mergeable as is.

Applies to every review that is explicitly requested. Reviewing other people's PRs is fine
when asked; closing, pushing to or editing them is not.

## Comments

- Put every suggestion that maps to a line as an **inline comment** on that line. Do not
  collect suggestions into one bulk message.
- Keep the review body short: the verdict and at most a one-line summary. Only points with
  no line to attach to (something missing from the PR, a whole-design question) go in the body.
- Write **impersonally**: "Worth confirming...", "Consider...", "This runs...". Avoid
  first person ("I found", "I'd expect").

## What to check

- Correctness, security, regressions, architectural consistency. Prefer actionable bugs
  over style preferences.
- **What the change could break elsewhere**: other callers, other code paths reading the same
  field or setting, other repositories, merge order, existing data. Raise these as comments
  instead of reading the diff in isolation.
- Do **not** check or mention CI/check status. Authors and reviewers handle that.

## Posting (GitHub)

Post one review through `gh api repos/<owner>/<repo>/pulls/<n>/reviews` with a JSON file
holding a `comments` array (`path`, `line`, `side`, `body`) and the verdict in `event`
(`REQUEST_CHANGES`, `COMMENT` or `APPROVE`).
