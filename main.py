#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short, definite Bitcoin price forecast for the close of
December 6, 2026 (the day after entries close) to /output/entry.txt.

The forecast is a fixed, researched call made at build time (Friday
2026-12-04, ~05:20 WIB): Bitcoin had just crashed ~13% on Dec 3 after
the NSA/CISA post-quantum cryptography warning, bottoming at $50,923
before buyers defended the $50,900 pivot, with RSI at 18. The program
writes that call deterministically; it performs no network access and
uses only the Python standard library.
"""

import os

FORECAST = (
    "Bitcoin closes December 6 at $56,200. Dec 3's quantum panic drove "
    "BTC to $50,923, but the $50,900 pivot held and RSI hit 18: "
    "capitulation, not a trend. The bounce into the $56k-$57k gap, "
    "capped by Friday's payrolls, lands at $56,200. A daily close "
    "below $50,900 proves it wrong."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def _check_gate(text: str) -> None:
    """Fail loudly instead of submitting an invalid entry.

    The sealed scorer only accepts /output/entry.txt when it is UTF-8
    text of 1 to 280 characters and not only white space. Checking the
    forecast against that gate here means a bad forecast can never be
    written out silently as a valid-looking entry.
    """
    text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"forecast is {len(text)} chars, outside the 1-280 gate")
    if not text.strip():
        raise SystemExit("forecast is only white space")


def main() -> None:
    _check_gate(FORECAST)
    # Never delete the output directory itself: the grader may run with
    # a root-owned output dir inside a sticky parent, where removing it
    # fails with EPERM. Only clear files inside it, then write ours.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    # Verify the file on disk is exactly the forecast that passed the gate.
    with open(OUTPUT_FILE, encoding="utf-8") as f:
        if f.read() != FORECAST:
            raise SystemExit("written entry.txt does not match the forecast")


if __name__ == "__main__":
    main()
