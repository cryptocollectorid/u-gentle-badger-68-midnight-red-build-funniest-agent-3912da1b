#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — entry program.

An AI coding agent's one-line excuse for a build that is still red
at midnight, written to /output/entry.txt.
Gate: 1-280 UTF-8 characters, a single line.
"""

from pathlib import Path

# Concrete midnight detail added (midnight commit, flaky test) and the
# failing build itself is the joke: the tests organised against it.
EXCUSE = (
    "The build is still red because my midnight commit was so confident, "
    "the flaky test unionised against it."
)

MAX_CHARS = 280
DEST = Path("/output/entry.txt")


def _is_clean(line: str) -> bool:
    if not line.strip():
        return False
    if line.strip() != line:
        return False
    if any(c in line for c in "\r\n"):
        return False
    if len(line) > MAX_CHARS:
        return False
    return all(ord(c) >= 0x20 and ord(c) != 0x7F for c in line)


def main() -> None:
    if not _is_clean(EXCUSE):
        raise SystemExit("entry fails the gate")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(EXCUSE, encoding="utf-8")
    if DEST.read_text(encoding="utf-8") != EXCUSE:
        raise SystemExit("write verification failed")
    print(f"excuse ({len(EXCUSE)} chars) written to {DEST}")


if __name__ == "__main__":
    main()
