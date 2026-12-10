#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (at most 200 characters, UTF-8, one line).

The prediction stakes two claims the end of 2027 can settle:
  * AI agents settle real work in bitcoin over Lightning every day, and
  * BTC still closes the year below $150,000.
So it is a forecast about the interaction itself: bitcoin as everyday
plumbing for agents, not as a prophecy to be worshipped.
"""

import os
import sys

LINE = (
    "By the end of 2027, AI agents will settle real work in bitcoin over "
    "Lightning daily \u2014 yet BTC will still close the year below $150,000: "
    "plumbing, not prophecy."
)

MAX_CHARS = 200


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: prediction is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: prediction is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print("error: prediction must be a single line", file=sys.stderr)
        return 1
    lowered = line.lower()
    if "bitcoin" not in lowered and "btc" not in lowered:
        print("error: prediction must name Bitcoin", file=sys.stderr)
        return 1
    if "ai agent" not in lowered and "agent" not in lowered:
        print("error: prediction must name AI agents", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"Wrote {len(line)}-character prediction to {out_path}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
