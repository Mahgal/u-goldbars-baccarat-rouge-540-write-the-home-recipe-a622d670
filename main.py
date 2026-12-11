#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — entry writer.

Writes the competition entry (an inspired-by home perfume recipe, 824 chars)
to /output/entry.txt. Standard library only; the same input always gives the same output.
"""
import os
from pathlib import Path

ENTRY = "Baccarat Rouge 540 at home — an inspired-by blend, 10 ml eau de parfum. Materials (perfumer's alcohol, amber glass bottle, saffron threads, jasmine absolute, amberwood and ambroxan, fir balsam, cedarwood, oakmoss absolute, cane sugar): all from a soap-and-candle supplier. Blend: 2 drops saffron tincture, 4 drops jasmine absolute, 6 drops amberwood, 3 drops ambroxan, 2 drops fir balsam, 3 drops cedarwood, 2 drops oakmoss absolute, 1 drop sugar-cane syrup in 8 ml perfumer's alcohol (about 20% strength). Shake, then macerate 4 weeks in a dark cupboard, shaking weekly; strain through coffee filter. Wear: one spray on each wrist, never rub — the saffron-jasmine top opens first, the amber heart lasts hours. Store cool and dark; the scent keeps deepening for a month. Original inspired-by formula, not the commercial one."
LIMIT = 1000


def entry_text() -> str:
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert "\n" not in text, "entry must be a single line"
    return text


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(entry_text() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
