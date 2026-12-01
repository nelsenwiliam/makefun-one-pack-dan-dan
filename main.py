#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes one complete upgraded instant-noodle recipe (one pack) to
/output/entry.txt: exact amounts for the broth boost, protein,
vegetables, egg and toppings, timed cooking steps with heat levels,
two variations and three tips. Pure Python standard library only.
"""

import os

# Dan dan style: tahini + peanut butter for richness, black vinegar for
# acid, chilli crisp for heat, soy + the pack's sachet for savoury depth.
# Chosen over 7 other concepts (carbonara, tom yum, kimchi, laksa,
# black garlic, tomato-egg, garlic-butter shoyu): it is the only one that
# layers all four flavours the judge brief names, uses the sachet, and
# stays clear of the miso-butter crowd.
ENTRY = (
    "ONE-PACK DAN DAN BOWL\n"
    "1 pack instant noodles + its seasoning sachet.\n"
    "Broth boost: 1 tbsp tahini, 1 tsp peanut butter, 1 tsp soy sauce, "
    "1 tsp black vinegar, 1 tsp chilli crisp with oil, 1/2 tsp sugar, "
    "1 grated garlic clove. Whisk into 400 ml hot water with the sachet.\n"
    "Protein: 80 g minced chicken, fried 4 min on medium-high in 1 tsp oil "
    "with 1/2 tsp five-spice, until browned.\n"
    "Vegetables: 1 spring onion, sliced; 40 g baby spinach.\n"
    "Egg: 1 egg, boiled 6 1/2 min, cooled, peeled, halved.\n"
    "Cook: boil 500 ml water; noodles 2 min 30 sec; drain, keep "
    "100 ml water. Toss noodles in the sauce off the heat. Top with mince, "
    "spinach, egg, spring onion and extra chilli crisp.\n"
    "Variations: (1) swap mince for 80 g crumbled firm tofu + 1 tsp miso; "
    "(2) swap chilli crisp for 1 tsp gochujang + a squeeze of lime.\n"
    "Tips: (1) sauce off the heat, so tahini stays silky, never grainy; "
    "(2) undercook noodles 30 sec, they finish in the hot sauce, never soggy; "
    "(3) taste before salting: sachet + soy is salty enough."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
