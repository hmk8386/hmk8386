#!/usr/bin/env python3
"""Helpers for the contribution snake workflow.

Usage:
    snake_tool.py touch <svg-path> <marker>
    snake_tool.py diff  <svg-path> <other-svg-path>

`touch` inserts/replaces a marker comment inside the SVG. `diff` compares two
SVGs after stripping the marker, so marker-only changes are ignored.
"""

import re
import sys

MARKER_RE = re.compile(r"<!-- daily-commit:.*?-->")


def strip_marker(svg: str) -> str:
    return MARKER_RE.sub("", svg, count=1)


def touch(path: str, marker: str) -> int:
    with open(path, encoding="utf-8") as f:
        svg = f.read()

    svg = strip_marker(svg)
    svg = re.sub(
        r"(<svg\b[^>]*>)",
        lambda m: m.group(1) + "<!-- daily-commit: " + marker + " -->",
        svg,
        count=1,
    )

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(svg)

    return 0


def diff(path_a: str, path_b: str) -> int:
    with open(path_a, encoding="utf-8") as f:
        a = strip_marker(f.read())
    with open(path_b, encoding="utf-8") as f:
        b = strip_marker(f.read())

    return 0 if a == b else 1


def main(argv) -> int:
    if len(argv) == 4 and argv[1] == "touch":
        return touch(argv[2], argv[3])
    if len(argv) == 4 and argv[1] == "diff":
        return diff(argv[2], argv[3])

    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
