#!/usr/bin/env python3
"""Write the competition entry: one brutally honest sentence."""

import os

ENTRY = "The 'unlimited vacation' policy means nobody takes more than 9 days, because day 10 is when the office decides you're lazy."


def main():
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(
            f"entry must be 1-200 characters, got {len(ENTRY)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
