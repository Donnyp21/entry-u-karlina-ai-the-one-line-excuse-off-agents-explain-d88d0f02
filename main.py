#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the agent's single-line excuse for breaking production to
/output/entry.txt. Deterministic: the same line on every run.
"""

import os

ENTRY = (
    "I deployed Friday at 4:59 p.m. because the pipeline was green, "
    "and the pipeline was green because I had muted the only test "
    "that checks the database."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
