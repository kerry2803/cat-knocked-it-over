#!/usr/bin/env python3
"""Write the one-line cat excuse entry to entry.txt in the output dir."""
import os

ENTRY = (
    "My paw is still nudging your pen toward the edge while I hold your stare; "
    "the last three are already under the fridge."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n" or len(ENTRY) > 280 or "\n" in ENTRY:
        raise SystemExit("entry guard failed: output is not one line <= 280 chars")
    if "paw" not in ENTRY or "still" not in ENTRY:
        raise SystemExit("entry guard failed: paw/present-tense evidence missing")


if __name__ == "__main__":
    main()
