#!/usr/bin/env python3
"""Insert/replace the daily-commit marker comment inside the snake SVG.

Usage:
    snake_tool.py touch <svg-path> <marker>
"""

import re
import sys

MARKER_RE = re.compile(r"<!-- daily-commit:.*?-->")


def touch(path: str, marker: str) -> int:
    with open(path, encoding="utf-8") as f:
        svg = f.read()

    svg = MARKER_RE.sub("", svg, count=1)
    svg = re.sub(
        r"(<svg\b[^>]*>)",
        lambda m: m.group(1) + "<!-- daily-commit: " + marker + " -->",
        svg,
        count=1,
    )

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(svg)

    return 0


def main(argv) -> int:
    if len(argv) == 4 and argv[1] == "touch":
        return touch(argv[2], argv[3])

    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
