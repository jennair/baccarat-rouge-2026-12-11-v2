"""Baccarat Rouge 540 home recipe (gram version, v2).

Writes the recipe to entry.txt. The recipe is 978 characters long.
"""

import os
from pathlib import Path

ENTRY = "BR540 Home Blend — inspired-by. Makes 10.00 g at 20%. Buy all nine at a perfumery supplier.\nWeigh on a 0.01 g scale. Concentrate 2.00 g, base first: ambroxan 10% in DPG 0.40 g, Iso E Super (amberwood) 0.30 g, ambergris accord 0.20 g, fir balsam 50% in ethanol 0.15 g, cedarwood 0.20 g, Evernyl 10% in DPG 0.10 g, ethyl maltol 10% in PG 0.30 g, Hedione 0.20 g, Safraleine 1% in DPG 0.15 g last — saffron last, its edge survives the amber. Warm DPG/PG to 35°C first — crystals must fully dissolve. Rest 48 h. Add 8.00 g perfumer's alcohol 96%: 2.00 + 8.00 = 10.00 g at 20%. Macerate 4 weeks dark, shake daily week one.\nDay 7 too sharp — wait; day 14 too sweet — next batch ethyl maltol −0.06 g, Iso E Super +0.06 g; cloudy — chill 1 h, coffee-filter; flat at week 4 — Safraleine 1% +0.03 g, rest 3 days. Settled when the sugar has sunk into the wood and it holds 6 hours on a blotter. Patch-test 24 h; 2 sprays, pulse points, never rub; store cool, dark, upright, away from flame."

def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
