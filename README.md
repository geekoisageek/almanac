# Almanac

A project-agnostic, agent-agnostic, version-tracked knowledge bank for coding agents.

```
knowledge/     canonical source (plain markdown, neutral frontmatter)
adapters/      generated per-tool output (do not edit)
scripts/       build tooling
index.md       topic map for agents
AGENTS.md      entry point read by most coding agents
```

## Use with Claude Code

```bash
claude plugin marketplace add geekoisageek/almanac
claude plugin install almanac@almanac
```

## Use with other agents

Add to the project's `AGENTS.md`: "Read `almanac/index.md` for shared standards", and
vendor the repo as a submodule or pinned tag.

## Contributing

Edit `knowledge/`, run `python3 scripts/build.py`, bump `VERSION` and `CHANGELOG.md`,
tag `vX.Y.Z`. CI fails when `adapters/` is stale.
