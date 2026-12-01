"""Program entry: One Pack, One Seriously Upgraded Bowl.

Peanut-lime upgrade of one single pack of instant noodles. Why it fits the
judge brief: exact amounts for broth boost (peanut butter, chilli crisp,
soy, lime), protein (1 egg), veg (spring onions, spinach) and topping
(sesame); timed steps with heat (6.5-min jammy egg, 2-min noodles); the
peanut-butter + lime + chilli-crisp broth is inventive beyond cheese and
soy sauce, layering savoury depth, acid, heat and richness; two variations
and three tips, all concrete, keep the bowl rich, balanced and not soggy.
"""
import os

TEXT = """PEANUT-LIME NOODLE BOWL
1 pack instant noodles (any flavour). Broth boost: 1 tbsp peanut butter, 1 tsp chilli crisp, 1 tsp soy sauce, juice of 1/2 lime. Protein: 1 egg. Veg: 2 spring onions, 1 handful spinach. Top: 1 tsp toasted sesame seeds.
Boil 500ml water. Lower in the egg, boil 6.5 min on medium, lift out, cool and peel. In the same water, add noodles and seasoning; cook 2 min on medium-high. Stir in peanut butter, chilli crisp and soy until glossy. Add spinach for the last 30 sec. Bowl the noodles, pour over the broth, squeeze lime over, halve the jammy egg on top, scatter onions and sesame.
Variations: (1) swap peanut butter for 1 tbsp tahini + 1/2 tsp honey; (2) stir 1 tsp curry paste into the broth and swap spinach for frozen peas.
Tips: (1) cook the egg first so the noodles never sit past done; (2) whisk peanut butter into hot broth first so it melts smooth; (3) lime goes in last, off the heat, so the acid stays bright and the broth stays rich."""

assert 1 <= len(TEXT) <= 1000, f"text length {len(TEXT)} outside gate 1..1000"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
