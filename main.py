#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call for
tomorrow plus the single catalyst behind it.

The call was set from the market as of 9 Dec 2026 (UTC): SOL was trading
around $61.50-$62.66, up about 5% on the day, after the FOMC rate decision.
The sharpest read is not the cut itself — it is what the cut does to the
people already short: funding had flipped negative (shorts paying longs),
short liquidations were running ahead of longs, and a Binance short
liquidation cluster sits at $60.47, already breached on the day. A cut that
reprices risk forces those trapped shorts to buy back, and that forced
buying is the mechanism that carries SOL to $65.00 tomorrow.
"""

import os

CALL = (
    "Tomorrow, SOL squeezes to $65.00 as the FOMC rate cut forces shorts "
    "trapped below the $60.47 Binance liquidation cluster to buy back."
)


def main() -> None:
    # The gate allows 1-160 UTF-8 chars, not only whitespace, one sentence.
    call = CALL.strip()
    assert call and len(call) <= 160, f"entry is {len(call)} chars, gate allows 1-160"
    assert call.endswith(".") and ". " not in call, "entry must be one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(call)
    print(CALL)
    print(f"wrote {len(CALL)} chars to {path}")


if __name__ == "__main__":
    main()
