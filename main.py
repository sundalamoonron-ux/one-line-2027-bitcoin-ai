#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), with no trailing
newline. Stdlib only; no network, no secrets, no reading outside the repo.

Market context at build time (CoinGecko, 2026-12-06 05:40 WITA):
BTC $43,745 (-9.19% 24h) after flushing to ~$41k; ETH $1,338.73
(-11.12% 24h). The call is written from the crash, not from the top:
AI agents do the buying that lifts Bitcoin past $200,000 in 2027, and
the same agents cause the 30% one-day crash with one bad prompt —
with no human left to blame.
"""

import os

LINE = "In 2027, AI agents push Bitcoin past $200,000 \u2014 then one bad prompt crashes it 30% in a day, and no human takes the blame."


def main() -> None:
    # Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 180
    # characters, not only white space.
    assert 1 <= len(LINE) <= 180, f"entry is {len(LINE)} chars, gate is 1-180"
    assert LINE.strip(), "entry must not be blank"
    assert "Bitcoin" in LINE and "AI" in LINE and "2027" in LINE, (
        "entry must name Bitcoin, AI and 2027 together"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Verify what was written, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "written entry does not match LINE"


if __name__ == "__main__":
    main()
