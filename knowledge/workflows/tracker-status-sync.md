---
title: Issue tracker status sync
description: Use when starting work on, or opening a PR for, a tracked issue; covers which status to set, parents, and when not to change status.
tags: [linear, workflow]
---

# Issue tracker status sync

Keep the board truthful without being asked.

## When to move status

- **In Progress** when work starts.
- **Awaiting Code Review** once the PR is open.
- Cover every issue the PR actually delivers (parent and sub-issues). Do not touch issues
  it does not deliver.

## Parents

Update parent issues too, including mixed parents whose other children have no PR yet.
Move the whole tree to the status matching the work in flight, not just the leaves.

**Umbrella stories:** for very large parents with many children, attach the PR and comment
but skip the status change. One child in review does not mean the story is.

## Guardrails

- **Never move backwards.** Compare the current status with the target and only advance.
  An issue already at or past the target is left alone (still attach the PR and comment).
- **Own issues only.** Never change the status of issues belonging to PRs you merely review.
- Do not invent requirements or make destructive changes.
