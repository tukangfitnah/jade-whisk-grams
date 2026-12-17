#!/usr/bin/env python3
"""Write the iced matcha latte entry text to /output/entry.txt.

Deterministic, standard library only, no network. If /output cannot be
written, falls back to entry.txt in the current directory.
"""

import os
from pathlib import Path

ENTRY = (
    "Iced Matcha Latte: Sift 4g ceremonial matcha into a bowl. "
    "Add 12g of 48g water at 75°C; stir to a smooth paste, then add "
    "the remaining 36g. Whisk with a bamboo whisk in a W motion "
    "20-30 seconds until foamy, no lumps (matcha:water 1:12). Stir "
    "12g honey into 180g cold whole milk until dissolved, pour over "
    "120g ice. Slowly pour matcha over "
    "the ice to layer it on top; stir before drinking. Tip: 75°C is "
    "the sweet spot—hotter turns matcha bitter, cooler leaves it "
    "clumpy and flat.\n"
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 500:
        raise SystemExit(f"entry length {len(ENTRY)} outside 1-500 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if out_dir:
        candidates.append(Path(out_dir) / "entry.txt")
    candidates.append(Path("/output/entry.txt"))
    candidates.append(Path("entry.txt"))
    last_error = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8", newline="\n")
            return
        except OSError as exc:  # /output unavailable: try local fallback
            last_error = exc
    raise SystemExit(f"could not write entry.txt: {last_error}")


if __name__ == "__main__":
    main()
