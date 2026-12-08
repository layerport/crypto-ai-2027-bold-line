#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction line for crypto and AI in 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (no trailing newline).

The prediction commits to a concrete, checkable 2027 outcome: autonomous
AI agents settling more on-chain payments than humans, with crypto as the
default currency of the machine economy. It is bold because it flips the
current order (humans dominate on-chain volume today) and specific because
the crossover can be measured in 2027.
"""

import os
import sys


ENTRY = (
    "In 2027, autonomous AI agents will settle more on-chain payments "
    "than humans, making crypto the default currency of the machine economy."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
