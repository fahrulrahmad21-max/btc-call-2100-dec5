"""Bitcoin price forecast for 21:00 WIB, 5 December 2026.

Writes one line to /output/entry.txt: a specific BTC/USD price for the
target hour plus the reasoning behind it. The gate accepts 1 to 280
characters of UTF-8 text, so the line is length-checked before it is
written.

The call: $50,750 at 21:00 WIB on 5 December 2026. The case is built
from the December 4 tape — BTC at $51,866, down 12% in 24 hours after
breaking $59,050 and then $52,000, with every bounce sold — pointing to
a test of the $50,990 low and the $50,000 magnet below it, invalidated
by a reclaim of $53,000.
"""

MAX_CHARS = 280

CALL = "BTC/USD $50,750 at 21:00 WIB, 5 Dec 2026."
EVIDENCE = (
    "Down 12% in 24h from $58,800 after breaking $59,050 then $52,000, "
    "and every bounce is sold. "
    "Momentum points to a test of the $50,990 low, "
    "with $50,000 the next magnet."
)
INVALIDATION = "Wrong if BTC reclaims $53,000."

LINE = f"{CALL} {EVIDENCE} {INVALIDATION}"

assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit {MAX_CHARS}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
