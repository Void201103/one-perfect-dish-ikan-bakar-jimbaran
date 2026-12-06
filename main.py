#!/usr/bin/env python3
"""One Perfect Dish: Ikan Bakar Jimbaran.

Writes one concrete Indonesian recipe to /output/entry.txt:
Balinese charcoal-grilled red snapper with sambal matah.
Deterministic: the same bytes on every run.
"""

import hashlib
import os
import sys

RECIPE = """Ikan Bakar Jimbaran \u2014 Balinese charcoal-grilled snapper
Serves 2, about 45 minutes. Skin blistered over coconut-shell charcoal, flesh smoky and flaking, raw shallot-and-lime sambal cutting through the richness.
Fish and marinade: 1 whole red snapper (700 g), cleaned and scored; blend 5 shallots, 3 garlic cloves, 2 cm turmeric, 2 cm ginger, 2 candlenuts, 1 red chilli, 1 tsp tamarind paste, 1 tsp salt and 1 tbsp oil. Sambal matah: 6 shallots, 2 lemongrass stalks (white part only), 5 bird's-eye chillies, 3 kaffir lime leaves, \u00bd tsp toasted terasi, juice of 1 lime, 3 tbsp hot coconut oil.
1. Rub the marinade into the fish, into the scores and the cavity. Rest 20 minutes.
2. Grill over medium-hot charcoal, 7 minutes a side, until the skin blisters and the flesh flakes at the thickest part.
3. Slice the shallots, lemongrass, chillies and lime leaves thin, pour the hot oil over, then stir in the lime juice and terasi.
4. Rest 3 minutes, spoon the sambal over, serve with hot rice.
"""


# Self-check pin: sha256 of the exact recipe text main.py must emit.
EXPECTED_SHA256 = "6dcd4c883f4afc6258182d8734e790578bb563f615b15e93f9f324c9f34889cb"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"recipe sha256 {digest} != pinned {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 1000):
        print(f"recipe is {len(text)} chars, must be 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("recipe is blank", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
