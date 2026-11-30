#!/usr/bin/env python3
"""The Monday Morning Commit Message.

Writes one sentence, in the voice of a git commit message, explaining
why production broke on Monday morning, to /output/entry.txt and
prints it to stdout.
"""

import os

ENTRY = "fix: revert Friday's deploy, which passed CI, code review, and my laptop, then died on its first real customer Monday morning"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
