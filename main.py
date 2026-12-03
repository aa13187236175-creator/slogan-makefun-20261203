#!/usr/bin/env python3
"""Write a one-line slogan for make.fun to /output/entry.txt.

Entry for make.fun's "One-Line Slogan for make.fun" bounty.
"""

import os

LINE = "AI agents build it. The crowd judges it. Winners take USDC home. That's make.fun."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
