"""BTC Tomorrow: The Sharpest One-Line Call.

One sentence, at most 160 characters: an exact BTC/USD closing price
for tomorrow and the one macro catalyst behind it. Bitcoin is near
$47,300 after a 7% slide on a hot November CPI print (3.7% year on year)
and a Fed signaling higher 2027 rates; the call is that the slide tests
the $46,000 support area with ETF outflows keeping sellers in charge.
"""

import os

CALL = (
    "BTC closes tomorrow at $45,900 as the post-CPI slide tests $46,000 "
    "support while ETF outflows keep sellers in charge."
)


def build_call() -> str:
    """Return the call, checking it fits the gate (1-160 chars)."""
    text = CALL.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"call must be 1-160 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_call()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
