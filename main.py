"""The commit subject for a Friday 17:02 production hotfix."""

import pathlib

SCOPE = "checkout"
FAULT = "null-total 500s"
SHIPPED_AT = "17:02"


def subject_line():
    # A real subject names the fault and the fix first; the hour
    # carries the rest of the confession on its own.
    head = f"fix({SCOPE}): stop {FAULT}"
    # 17:02 is two minutes past the hour everyone wanted to leave.
    tail = f"shipped Friday {SHIPPED_AT}, pray Monday agrees"
    return head + "; " + tail


def emit():
    line = subject_line()
    assert "\n" not in line
    assert 1 <= len(line) <= 100, len(line)
    target = pathlib.Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    emit()
