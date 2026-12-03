---
title: Addressing review feedback on your own PR
description: Use after resolving reviewer comments on a PR you authored; covers re-requesting review.
tags: [review, github]
---

# Addressing review feedback

After pushing fixes and replying to or resolving a reviewer's threads, **re-request review**
from each reviewer whose comments were addressed:

```bash
gh api repos/<owner>/<repo>/pulls/<n>/requested_reviewers -X POST -f "reviewers[]=<login>"
```

A changes-requested review stays blocking until the reviewer looks again, and replies alone
do not notify them. This includes automated fix runs triggered by CI or review events.

**Exception:** skip it when the PR is already approved and mergeable. Nothing is blocked, so
the request would only be noise.

Only act on PRs you authored.
