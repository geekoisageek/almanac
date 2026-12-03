#!/usr/bin/env python3
"""Generate adapters/ from knowledge/. Stdlib only. Use --check to verify freshness."""
import json, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CLAUDE_MODELS = {"deep": "opus", "standard": "sonnet", "light": "haiku"}


def parse(path):
    text = path.read_text()
    _, fm, body = text.split("---\n", 2)
    meta = {}
    for line in fm.strip().splitlines():
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()
    return meta, body.lstrip("\n")


def build_claude(out):
    plugin = out / "adapters/claude"
    (plugin / ".claude-plugin").mkdir(parents=True)
    (plugin / "agents").mkdir()
    version = (ROOT / "VERSION").read_text().strip()
    (plugin / ".claude-plugin/plugin.json").write_text(json.dumps({
        "name": "almanac",
        "version": version,
        "description": "Shared, project-agnostic agent roles and workflows.",
    }, indent=2) + "\n")
    for src in sorted((ROOT / "knowledge/roles").glob("*.md")):
        meta, body = parse(src)
        fm = [f"name: {meta['name']}", f"description: {meta['description']}",
              f"model: {CLAUDE_MODELS[meta['tier']]}"]
        if "effort" in meta:
            fm.append(f"effort: {meta['effort']}")
        if meta.get("readonly") == "true":
            fm.append("disallowedTools: Edit, Write, NotebookEdit")
        (plugin / "agents" / src.name).write_text("---\n" + "\n".join(fm) + "\n---\n\n" + body)
    build_claude_skills(plugin)


def build_claude_skills(plugin):
    for src in sorted((ROOT / "knowledge/workflows").glob("*.md")):
        meta, body = parse(src)
        d = plugin / "skills" / src.stem
        d.mkdir(parents=True)
        (d / "SKILL.md").write_text(
            f"---\nname: {src.stem}\ndescription: {meta['description']}\n---\n\n{body}")


def main():
    out = ROOT / ".build-tmp"
    shutil.rmtree(out, ignore_errors=True)
    build_claude(out)
    target = ROOT / "adapters"
    if "--check" in sys.argv:
        import filecmp
        diff = filecmp.dircmp(out / "adapters", target)
        stale = diff.left_only or diff.right_only or diff.diff_files or any(
            _stale(s) for s in diff.subdirs.values())
        shutil.rmtree(out)
        sys.exit("adapters/ is stale: run scripts/build.py" if stale else 0)
    shutil.rmtree(target, ignore_errors=True)
    shutil.move(str(out / "adapters"), target)
    shutil.rmtree(out)


def _stale(d):
    return d.left_only or d.right_only or d.diff_files or any(_stale(s) for s in d.subdirs.values())


if __name__ == "__main__":
    main()
