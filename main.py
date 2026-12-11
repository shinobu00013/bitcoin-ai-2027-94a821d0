#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI (renewal v2).

Writes a single honest, checkable prediction to /output/entry.txt.

The prediction: before 2027 is over, a court hands down the first ruling
that pins legal liability for a bitcoin payment on the AI agent that made
it, rather than on the human or company running it. The test is public and
sharp: the published ruling itself must name the agent or system as the
liable party, not merely its operator.
"""

import os

PREDICTION = (
    "By the end of 2027, a court will hold an AI agent itself \u2014 not "
    "its operator \u2014 liable for a bitcoin payment it made, the first "
    "ruling to name the agent, not the human, as the responsible party."
)

MAX_CHARS = 200


def main():
    line = PREDICTION.strip()
    assert line, "prediction must not be empty"
    assert "\n" not in line, "prediction must be a single line"
    assert len(line) <= MAX_CHARS, (
        f"prediction is {len(line)} characters, over the {MAX_CHARS} limit"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)}-character prediction to /output/entry.txt")


if __name__ == "__main__":
    main()
