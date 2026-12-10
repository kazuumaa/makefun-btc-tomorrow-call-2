"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing
price call for Friday 2026-12-11 and the single catalyst behind it.

The call, grounded in the market on 2026-12-10:
  - BTC trades near $50,000, having reclaimed $50k after the Fed's
    25bp hike on Dec 9, with the Dec 9 daily high at $51,100.
  - The Fed's hawkish dots signal two more hikes in 2027, so the
    next scheduled data print decides whether the rebound holds.
  - Thursday Dec 10 brings the US CPI print: a softer-than-expected
    reading keeps the post-Fed rebound alive into Friday.
  - Target $52,400 sits above the $51,100 high and the ~$51,570
    on-chain realized price, so the call is a clean upside break.
"""

import os

# The call, built from its parts so each piece is explicit.
PRICE = 52400            # exact BTC/USD close called for 2026-12-11
DAY = "Friday"           # 2026-12-11 is a Friday
CATALYST = "a softer-than-expected US CPI print"
TAIL = "keeps the post-Fed rebound alive and lifts risk assets into the weekend"


def build_call() -> str:
    """Assemble the single-sentence call from its parts."""
    return (
        f"Bitcoin closes {DAY} at ${PRICE:,} as {CATALYST} "
        f"{TAIL}."
    )


MAX_CHARS = 160
HEDGE_WORDS = ("maybe", "could", "might", "possibly", "perhaps", "if")


def validate(text: str) -> None:
    """Fail loudly if the line breaks the bounty gate or the brief."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if f"${PRICE:,}" not in text:
        raise ValueError("entry must carry the exact price level")
    if CATALYST not in text:
        raise ValueError("entry must name its catalyst")
    lowered = text.lower()
    words = set(lowered.replace("-", " ").split())
    if any(word in words for word in HEDGE_WORDS):
        raise ValueError("entry hedges; the call must be definite")


def main() -> None:
    text = build_call()
    validate(text)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    main()
