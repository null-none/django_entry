import difflib


def diff_revisions(from_revision, to_revision):
    diff_lines = difflib.unified_diff(
        from_revision.content.splitlines(),
        to_revision.content.splitlines(),
        lineterm="",
    )
    rows = []
    for line in diff_lines:
        if line.startswith("+++") or line.startswith("---"):
            continue
        if line.startswith("@@"):
            rows.append(("hunk", line))
        elif line.startswith("+"):
            rows.append(("add", line))
        elif line.startswith("-"):
            rows.append(("del", line))
        else:
            rows.append(("context", line))
    return rows
