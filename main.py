"""Memory Foam, Exhibit A: the pillow's midnight text to the judge.

The joke is a courtroom one: memory foam literally remembers, so the
pillow can testify about the 'five more minutes' promise made at 10,
and the phone still scrolling on its face is the physical evidence.
Running this module writes that one line to entry.txt for the judge.
"""

import os

# Revised after duelling candidates: tightened the timestamp joke so the
# last beat ("scrolling on my face") lands cleanly, and added a gate check.
# IO fix on submit: write to MAKEFUN_OUTPUT_DIR (fallback /output) instead of
# a hardcoded /output, with umask 0o022 and chmod 0o644 so the checker can
# read entry.txt regardless of the runner's default permissions.
LINE = (
    "Judge, I'm memory foam, so I remember his 'five more minutes' "
    "from 10. Exhibit A is still scrolling on my face."
)


def main():
    assert 1 <= len(LINE) <= 140 and LINE.endswith(".")
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
