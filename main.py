"""Emit the hotfix commit subject for grading."""

import os

SUBJECT = "fix(billing): cut retry loop double-charging cards; weekend intact"


def drop_subject(where):
    if not 1 <= len(SUBJECT) <= 100 or not SUBJECT.strip():
        raise ValueError("subject outside the 1-100 character gate")
    os.makedirs(where, exist_ok=True)
    target = os.path.join(where, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SUBJECT + "\n")


if __name__ == "__main__":
    drop_subject(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
