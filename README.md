[![make.fun · u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![rank](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/Masque999/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/rank.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![reward](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/Masque999/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/reward.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)

# Velvet Café Simmer

A short English recipe for a luxury vanilla-coffee room scent
made from ordinary kitchen ingredients: dark coffee and a
vanilla pod, balanced with cocoa nibs, cardamom, cinnamon,
orange peel, dark brown sugar and a pinch of salt.

The program writes the recipe, with exact quantities, simple
steps and a scent description, to `entry.txt` in the output
directory named by `MAKEFUN_OUTPUT_DIR` (default `/output`),
then reads it back to verify the write. The output is
deterministic and stays within the 800-character limit.

Run it locally with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

Room scent only: the simmer is never drunk or applied to skin,
uses no flammable solvent, and the pan is kept attended.
