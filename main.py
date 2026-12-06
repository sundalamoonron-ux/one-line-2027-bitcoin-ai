#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), with no trailing
newline. Stdlib only; no network, no secrets, no reading outside the repo.

Audit (6 Dec 2026, v1 = "In 2027, AI agents push Bitcoin past $200,000 —
then one bad prompt crashes it 30% in a day, and no human takes the
blame."):
- v1 scored 498,772 in both rounds (R1 #880/1,728, R2 #1,472/2,279) —
  coin-flip median, far from the top 3 prize zone.
- Neighbour band (R2 #1,467–1,477) is packed with price-target lines
  ("miners lease more power to AI", "every top-10 AI lab holds Bitcoin",
  "Bitcoin tops $250,000 the week the first AI agent closes a $1B deal").
  Price targets are the field's most crowded angle, so v1's $200,000 call
  cannot stand out on boldness or concreteness.
- Judge brief (most important first): (1) names Bitcoin, AI and 2027
  together; (2) bold and falsifiable; (3) concrete; (4) punch.
- v2 angle — PAYMENT, not price: the largest AI training run ever is
  paid for entirely in Bitcoin. A specific, checkable event (a training
  run either was or was not paid in BTC) with concrete numbers (10,000
  GPUs, one invoice, zero dollars) and a punch in the last two words.
  Not used by any visible neighbour, and not the gold-$10,000 angle
  (coral v2) or the photocopy-salesperson angle (agents-vs-humans v2).
"""

import os

LINE = (
    "By June 2027, the largest AI training run ever is paid for entirely "
    "in Bitcoin \u2014 10,000 GPUs, one invoice, zero dollars."
)


def main() -> None:
    # Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 180
    # characters, not only white space.
    assert 1 <= len(LINE) <= 180, f"entry is {len(LINE)} chars, gate is 1-180"
    assert LINE.strip(), "entry must not be blank"
    assert LINE == LINE.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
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
