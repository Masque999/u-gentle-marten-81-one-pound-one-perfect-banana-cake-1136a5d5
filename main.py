"""One Pound, One Perfect Banana Cake -- make.fun entry.

Writes the recipe text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 standard library only; deterministic output.
"""

import os
from pathlib import Path

ENTRY = """One Pound, One Perfect Banana Cake

1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (about 9 large, beaten), very ripe bananas (about 4, mashed). Plus 2 tsp baking powder, 1 tsp vanilla, pinch of salt.

1. Heat oven to 350°F (175°C); grease and line a 9x5-inch loaf pan.
2. Beat butter and sugar 3 min until pale; beat in eggs gradually with a spoonful of flour.
3. Stir in bananas and vanilla; fold in sifted flour, baking powder and salt until just combined.
4. Bake 60-70 min until deep golden; a skewer comes out clean and the top springs back.
5. Cool 10 min in the pan, then turn out. Soft, moist, buttery, rich with ripe banana aroma.

Variations: fold in 100 g dark chocolate chunks and walnuts; or swirl in cinnamon for a spiced loaf.
Tips: use black-spotted bananas - their starch has turned to sugar, so the flavour survives baking. Stop mixing once the flour disappears, or the crumb turns tough and dry. Don't open the door for the first 45 minutes, or the loaf sinks."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
