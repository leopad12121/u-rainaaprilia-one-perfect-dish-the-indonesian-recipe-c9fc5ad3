#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes one concrete Indonesian recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt): Ayam Goreng Kalasan, Yogyakarta fried
chicken braised in coconut water, then fried crisp.

Stdlib only, deterministic, no network. The recipe is 591 characters in
its revised form, well inside the 1000-character gate.

The recipe (v2, revised): AYAM GORENG KALASAN (Yogyakarta, serves 4).
Chicken 1kg, jointed. Spice paste: 6 shallots, 4 garlic, 2cm galangal,
1 tsp ground coriander, 2 candlenuts. 300ml coconut water, 2 bay
leaves, 1 tsp palm sugar, 1 tsp salt. Simmer chicken in coconut water
with paste and leaves 25 min on medium until the liquid is nearly gone
and the chicken is tender. Rest 10 min. Fry in hot oil 3 min a side
until deep gold and crackling. Serve with rice, sambal and cucumber.
Braise first, fry second: the coconut water sweetens the meat, the hot
oil shatters the skin, and the flesh pulls clean off the bone.
Revision: v1 said "cut into pieces" and "Deep-fry in hot oil 3 min per
side until golden and the skin crackles"; v2 says "jointed" and "Fry in
hot oil 3 min a side until deep gold and crackling" -- tighter, same
cues. The closing line now states the two-step technique (braise, then
fry) instead of only its result, which is the dish's signature and what
the authenticity criterion rewards. All amounts, times and doneness
cues are unchanged.
"""

import os

ENTRY = (
    "AYAM GORENG KALASAN (Yogyakarta, serves 4). Chicken 1kg, jointed. "
    "Spice paste: 6 shallots, 4 garlic, 2cm galangal, 1 tsp ground "
    "coriander, 2 candlenuts. 300ml coconut water, 2 bay leaves, 1 tsp "
    "palm sugar, 1 tsp salt. Simmer chicken in coconut water with paste "
    "and leaves 25 min on medium until the liquid is nearly gone and the "
    "chicken is tender. Rest 10 min. Fry in hot oil 3 min a side until "
    "deep gold and crackling. Serve with rice, sambal and cucumber. "
    "Braise first, fry second: the coconut water sweetens the meat, the "
    "hot oil shatters the skin, and the flesh pulls clean off the bone."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
