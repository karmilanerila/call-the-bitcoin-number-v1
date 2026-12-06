#!/usr/bin/env python3
"""Call the Bitcoin number: write one price call plus one sentence of reason.

The entry names a definite Bitcoin price for 00:00 UTC on 8 December 2026 and
gives the causal driver behind it, grounded in the market tape of 6 December
2026: a $3.9B liquidation flush, $2.18B of BTC longs wiped, OKX open interest
down 20%, and the $45,884 resistance above the $42,000 double bottom.
"""

import os
import re

PRICE = 45884
MOMENT = "00:00 UTC on 8 December 2026"


def reason_sentence() -> str:
    """One sentence: the named driver and the checkable levels behind it."""
    level = f"${PRICE:,}"
    return (
        "the $3.9B liquidation flush wiped $2.18B of longs and cut OKX open "
        f"interest 20%, so with forced sellers gone the bounce runs to the "
        f"{level} resistance the composite scores 82/100"
    )


def build_entry() -> str:
    """One number for the named moment, then one sentence of reasoning."""
    text = f"${PRICE:,} at {MOMENT} because {reason_sentence()}."
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # Sentence-ending full stops only: a "." followed by space or end of
    # text. Decimal points such as the one in "$2.18B" do not end a sentence.
    if len(re.findall(r"\.(?=\s|$)", text)) != 1 or not text.endswith("."):
        raise ValueError("reason must be exactly one sentence")
    return text


def main() -> None:
    text = build_entry()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, must be 1-280")
    encoded = text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(encoded)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        if handle.read() != encoded:
            raise ValueError("written entry does not match built entry")


if __name__ == "__main__":
    main()
