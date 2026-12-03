# Almanac

Shared, project-agnostic, versioned knowledge for coding agents.

- Start at [index.md](index.md) and open only the files relevant to the task.
- `knowledge/` is the single source of truth. Never edit `adapters/` by hand.
- After changing `knowledge/`, run `python3 scripts/build.py` and commit the result.
- Keep content free of project, repo, ticket-prefix and path specifics.
- Bump `VERSION`, update `CHANGELOG.md`, and tag releases as `vX.Y.Z`.
