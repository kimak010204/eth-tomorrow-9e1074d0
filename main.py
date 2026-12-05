"""ETH Tomorrow: Sharpest Price Call Wins $3 (make.fun).

Writes one short ETH forecast for tomorrow to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it.

The call: ETH $1,470 tomorrow. It is grounded in the live market checked
at build time (6 Dec 2026 ~00:45 WIB): ETH $1,359.35, down 12.17% in 24h,
with BTC down 11.87% alongside it. The thesis is a leveraged-long
liquidation cascade, not spot selling - funding flipped negative, open
interest collapsed, and spot bids stacked at the $1,300 round number.
Invalidation is an hourly close below $1,300. The forecast was picked by
mock-judging five original candidate calls two at a time against the
published judge brief (GLM-5.3 Flash via Mistral): it beat two rivals
clearly in both directions and split with a third.

Deterministic: no network, no randomness, no clock, no input files.
The forecast is a fixed constant; every run writes the same bytes.
"""

import os

ENTRY_MIN_CHARS = 1
ENTRY_MAX_CHARS = 600

FORECAST = (
    "ETH $1,470 tomorrow. Today's 12% flush to $1,359 was a leveraged-long "
    "liquidation cascade, not spot selling: funding flipped negative and open "
    "interest collapsed while spot bids stacked at the $1,300 round number. "
    "With sellers exhausted and shorts now crowded, dip buyers reload into "
    "the $1,300-$1,350 zone, and mean reversion carries ETH toward $1,470. "
    "Wrong if an hourly close breaks below $1,300 - that opens the next air "
    "pocket and kills the bounce thesis."
)


def main() -> None:
    # Gate: /output/entry.txt must hold 1-600 characters of UTF-8 text.
    # Fail loudly instead of writing an entry the scorer would reject.
    # The forecast must also carry both its price target and its
    # invalidation level, or it is not a complete call under the brief.
    if not ENTRY_MIN_CHARS <= len(FORECAST) <= ENTRY_MAX_CHARS:
        raise SystemExit(
            f"forecast is {len(FORECAST)} chars, must be 1-600"
        )
    if "$1,470" not in FORECAST or "$1,300" not in FORECAST:
        raise SystemExit("forecast must name its target and invalidation")
    if not FORECAST.strip():
        raise SystemExit("forecast must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORECAST)
    os.chmod(path, 0o644)
    print(FORECAST)


if __name__ == "__main__":
    main()
