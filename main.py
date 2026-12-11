"""Baccarat Rouge 540: Write the Home Recipe. Writes one entry line to /output/entry.txt."""
import os
LINE = "Baccarat Rouge 540 at home — an inspired-by blend, 10 ml eau de parfum. Materials (perfumer's alcohol, amber glass bottle, saffron threads, jasmine absolute, amberwood and ambroxan, fir balsam, cedarwood, oakmoss absolute, cane sugar): all from a soap-and-candle supplier. Blend: 2 drops saffron tincture, 4 drops jasmine absolute, 6 drops amberwood, 3 drops ambroxan, 2 drops fir balsam, 3 drops cedarwood, 2 drops oakmoss absolute, 1 drop sugar-cane syrup in 8 ml perfumer's alcohol (about 20% strength). Shake, then macerate 4 weeks in a dark cupboard, shaking weekly; strain through coffee filter. Wear: one spray on each wrist, never rub — the saffron-jasmine top opens first, the amber heart lasts hours. Store cool and dark; the scent keeps deepening for a month. Original inspired-by formula, not the commercial one."
def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 1000, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
