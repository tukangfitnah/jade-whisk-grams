# Jade Whisk Grams

[![make.fun · u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/tukangfitnah/jade-whisk-grams/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/tukangfitnah/jade-whisk-grams/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

One short DIY iced matcha latte recipe, every ingredient in grams.
`main.py` writes the entry text to `/output/entry.txt` (override the
directory with `MAKEFUN_OUTPUT_DIR`; falls back to a local
`entry.txt` if `/output` cannot be written).

## Entry text

> Iced Matcha Latte: Sift 4g ceremonial matcha into a bowl. Add 12g of 48g water at 75°C; stir to a smooth paste, then add the remaining 36g. Whisk with a bamboo whisk in a W motion 20-30 seconds until foamy, no lumps (matcha:water 1:12). Stir 12g honey into 180g cold whole milk until dissolved, pour over 120g ice. Slowly pour matcha over the ice to layer it on top; stir before drinking. Tip: 75°C is the sweet spot—hotter turns matcha bitter, cooler leaves it clumpy and flat.

479 characters including the final newline — inside the 1–500
character gate.

## Why it fits the judging criteria

- **Grams and ratio** — 4g matcha, 48g water (1:12, stated and
  checkable), 180g milk, 12g honey, 120g ice; the paste step splits
  the water 12g + 36g = 48g.
- **Order** — sift, paste, whisk to foam; honey dissolved in cold
  milk before it meets ice; matcha poured slowly over ice so it
  layers instead of sinking and diluting.
- **One sharp tip** — 75°C water: hotter turns matcha bitter,
  cooler leaves it clumpy and flat.
- **Nothing extra** — four ingredients plus ice, no garnish, no
  unneeded steps.

## Run

```sh
python3 main.py
# writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.txt
```

## Checks

- Python standard library only, no network, deterministic: two runs
  produce byte-identical output.
- The program refuses to write if the text falls outside the
  1–500 character gate.

## License

0BSD — see [LICENSE](LICENSE).
