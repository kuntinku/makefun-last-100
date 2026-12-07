#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry.

Writes a single funny sentence to /output/entry.txt: exactly what the
entrant would spend their last $100 on and why — $60 on tacos for
friends, $30 on gas to get home, and the last $10 on a lottery ticket,
because if you're going broke, go broke full, generous, and still
delusional enough to win it all back.
"""

import os

ENTRY = (
    "$60 on tacos for my friends, $30 on gas to get home, and the last "
    "$10 on a lottery ticket — if I'm going broke, I'm going broke full, "
    "generous, and just delusional enough to win it all back."
)

# The competition gates entry.txt at 1-280 characters (line + newline).
# Enforce it here so a too-long line fails loudly at build time instead
# of silently losing to the gate on the server.
MAX_CHARS = 280


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) + 1 <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line) + 1} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
