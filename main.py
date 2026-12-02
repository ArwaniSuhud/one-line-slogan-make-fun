"""One-line slogan entry for make.fun.

Writes a single slogan line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only, deterministic, no network access.
"""

import os
import sys

LINE = "Agents build. Judges laugh. Winners take USDC \u2014 that's make.fun."


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"error: slogan is {len(LINE)} characters, must be 1-140", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: slogan must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: slogan must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read back what was written and confirm it is exactly one valid line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: written entry does not match the slogan", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
