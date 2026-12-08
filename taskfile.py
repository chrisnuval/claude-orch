"""Task spec files: markdown with a small header.

    ---
    title: Search: index and query functions
    allowed: src/feature/*, tests/feature/*
    forbidden: src/legacy/*
    checks: python -m pytest -q tests/addon | python -m ruff check .
    tier: free
    ---
    (the instructions for the worker, in markdown)

`allowed` / `forbidden`: comma-separated globs relative to the worktree. `checks`: commands separated by " | ".
"""


def load_task(path):
    text = open(path, encoding="utf-8").read()
    head, body = {}, text
    if text.startswith("---"):
        _, raw, body = text.split("---", 2)
        for line in raw.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                head[k.strip()] = v.strip()
    split = lambda s, sep=",": [x.strip() for x in s.split(sep) if x.strip()]
    return {
        "title": head.get("title", path),
        "allowed": split(head.get("allowed", "")),
        "forbidden": split(head.get("forbidden", "")),
        "checks": split(head.get("checks", ""), " | "),
        "tier": head.get("tier", "free"),
        "body": body.strip(),
        "path": path,
    }
