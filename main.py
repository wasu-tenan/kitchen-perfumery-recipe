"""Kitchen Perfumery entry: writes the recipe text to entry.txt.

The recipe is an original inspired-by blend built only from the public
notes of La Vie Est Belle. Amounts: top 0.6+0.6, heart 0.9+0.9+0.6,
base 0.9+0.8+0.3+0.4 = 6.0 g fragrance oils, plus 24.0 g perfumer's
alcohol, for a 30.0 g total (20% scent strength).
"""

import os
from pathlib import Path

ENTRY = """Maya's first original spray, inspired by La Vie Est Belle: 30.0g, 14 days
For one 50ml amber bottle on a 0.1g scale, weigh fragrance oils: TOP blackcurrant 0.6g, pear 0.6g; HEART iris 0.9g, jasmine 0.9g, orange blossom 0.6g; BASE praline 0.9g, vanilla 0.8g, patchouli 0.3g, tonka bean 0.4g. Add perfumer's alcohol 24.0g. Total 6.0g oils + 24.0g alcohol = 30.0g (20% scent): bright fruit, soft flowers, sweet praline-vanilla warmth.
Tare the bottle. Add base, heart, top, then alcohol, taring between additions. Cap and shake 30 seconds until clear.
Label it with the date. Macerate 14 days in a dark cupboard at 18-22C, shaking 10 seconds daily. Day 14: spray a paper strip; if harsh, rest 7 more days.
Patch test: 1 spray inside your elbow, wait 24 hours; do not wear if it itches or reddens."""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
