"""Bitcoin price forecast for 21:00 WIB, 5 December 2026.

Writes one line to /output/entry.txt: a specific BTC/USD price for the
target hour plus the reasoning behind it. The gate accepts 1 to 280
characters of UTF-8 text.
"""

MAX_CHARS = 280

LINE = (
    "BTC/USD $50,750 at 21:00 WIB, 5 Dec 2026. "
    "Down 12% in 24h after breaking $59,050 then $52,000, and every bounce is sold. "
    "Momentum points to a test of the $50,990 low, with $50,000 the next magnet. "
    "Wrong if BTC reclaims $53,000."
)

assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit {MAX_CHARS}"

if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
