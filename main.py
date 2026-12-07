"""Christmas Day Bitcoin Call entry.

Writes one fixed English BTC analysis (786 characters, plain ASCII)
to /output/entry.txt. Deterministic, standard library only.

Revision: the call is now tied explicitly to the 18 days left to
Christmas and to a quantified 7% relief bounce ($46,300 -> $49,500),
with falsification triggers on both sides (another $700m ETF outflow
day or a close below $41,000 on the downside; ETF inflows flipping
positive on the upside), instead of a one-sided invalidation. A
self-check validates the gate constraints before anything is written.
"""

import os
import re

ENTRY = (
    "BTC is $46,300 on Dec 7, up from a weekend low of $40,953, "
    "lowest since Jan 2024, after AI-encryption fears hit old wallets. "
    "Flow drives the next 18 days: US spot ETFs shed 13,531 BTC "
    "($716m) on Dec 3, worst in six months and 30x the ~450 BTC/day "
    "miners issue after the 2024 halving, after $6.2bn left in "
    "November. $2.2bn of long liquidations on Dec 3-4 flushed "
    "leverage, but 1.2%/yr funding shows no crowded shorts to squeeze, "
    "and a Fed hike priced for Dec 9 with the 10-year near 5% keeps "
    "the dollar bid in thin holiday trade. I assume outflows fade, "
    "not reverse: enough for a 7% relief bounce, not a trend change. "
    "Another $700m outflow day or a close below $41,000 proves me "
    "wrong; ETF inflows break it upward. Christmas Day 2026 call: "
    "$49,500, range $43,000-$56,000, 50% confidence."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 800 characters.
MAX_CHARS = 800


def _money(text: str) -> int:
    return int(text.replace("$", "").replace(",", ""))


def validate(entry: str) -> None:
    """Fail loudly rather than write an entry the gate would reject."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate is 1-{MAX_CHARS}")
    if not entry.isascii():
        raise ValueError("entry must be plain ASCII")
    if entry != entry.strip() or "  " in entry or "\n" in entry:
        raise ValueError("entry must be one trimmed line, single-spaced")
    # The judged shape: dated drivers, an assumption, a falsifier, and a
    # closing Christmas Day call with range and stated confidence.
    for marker in ("Dec 7", "Dec 3", "I assume", "proves me wrong",
                   "Christmas Day 2026 call:"):
        if marker not in entry:
            raise ValueError(f"entry is missing required marker: {marker!r}")
    call = re.search(
        r"Christmas Day 2026 call: (\$[\d,]+), range "
        r"(\$[\d,]+)-(\$[\d,]+), (\d+)% confidence\.$",
        entry,
    )
    if call is None:
        raise ValueError("entry must end with call, range and confidence")
    price, low, high, confidence = call.groups()
    if not _money(low) < _money(price) < _money(high):
        raise ValueError("headline call must sit inside its own range")
    if not 1 <= int(confidence) <= 99:
        raise ValueError("confidence must be a stated percentage")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
