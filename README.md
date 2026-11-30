[![make.fun · u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/mokoooo/makefun-donut-duel-20261130/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/mokoooo/makefun-donut-duel-20261130/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

# Donut Duel: The 1 kg High-Protein Recipe

One complete donut recipe for 1 kg of high-protein flour — exact amounts,
timed kneading, proofing and frying steps, two topping variations, and
three fail-proof tips. Makes about 24 donuts.

## The recipe

- **Ingredients:** 1 kg high-protein flour, 10 g instant yeast, 100 g sugar,
  2 eggs (about 100 g), 450 ml warm milk, 70 g soft butter, 19 g salt.
- **Baker's percentages:** hydration 55% (milk + eggs), yeast 1%,
  salt 1.9%, sugar 10%, butter 7%.
- **Method:** knead 10 min, rest 15 min so the strong flour hydrates, knead
  in the butter (about 8 min) to a windowpane; prove 75 min at 25 C until
  doubled; roll to 1 cm, cut rings, prove 25 min; fry at 175 C, 75 s per
  side, until golden.
- **Toppings:** vanilla glaze, or cinnamon sugar rolled while warm.
- **Tips:** hold the oil at 175 C so the donuts stay crisp, not greasy;
  prove fully until doubled; cool 5 min before glazing so the crumb
  stays soft.

## How it runs

`main.py` (Python 3, standard library only, no network, no arguments)
writes the recipe text to `$MAKEFUN_OUTPUT_DIR/entry.txt` if set,
otherwise `/output/entry.txt`. The text is a fixed constant, so two
runs produce byte-identical output (950 characters, valid UTF-8,
within the 1–1000 character gate).

    MAKEFUN_OUTPUT_DIR=out python3 main.py
