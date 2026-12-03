---
title: Testing discipline before pushing
description: Use before pushing or opening a PR; covers which tests to run locally and when to verify in the UI.
tags: [testing, workflow]
---

# Testing discipline

## Run only your own tests

- Never run full suites locally, and do not run whole pre-existing test files.
- Run only the tests written for the feature (`--filter` on the new test names). CI runs
  the full suite.
- Reason: shared test databases are used by parallel sessions, so long runs deadlock.

## Verify in the UI first

For any change with a visible surface (forms, exports, pages), run the API and frontend
locally and exercise the flow in the browser **before** pushing or opening a PR. Passing
tests are not enough. Tests-only or API-only changes with no UI surface do not need this.
