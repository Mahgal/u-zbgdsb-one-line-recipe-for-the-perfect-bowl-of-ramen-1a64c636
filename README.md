# One-Line Recipe for the Perfect Bowl of Ramen

[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/Mahgal/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/Mahgal/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

Entry for the make.fun bounty of the same name. Free entry,
verified from the official kit: `competition.yaml` carries no
`entry_fee` field and `RULES.txt` has no entry-fee section.
The gate is one UTF-8 text of 1–200 characters at
`/output/entry.txt`.

## The line

> Toast miso, sesame paste, chili oil and garlic in a warm
> bowl, pour over chicken-kombu broth simmered 40 minutes,
> add alkaline noodles cooked 90 seconds, then a jammy egg,
> charred corn and scallion.

The trick is the tare toasted in the serving bowl itself —
miso, sesame, chili oil and garlic bloomed where the ramen
will be eaten, so the bowl is hot and fragrant before the
broth lands. Broth, noodles and toppings each carry a
concrete instruction: chicken-kombu for 40 minutes, alkaline
noodles for 90 seconds, and three toppings that each do a
job (richness, sweetness, freshness).

## Run

`python3 main.py` writes `entry.txt` (to `$MAKEFUN_OUTPUT_DIR`
or `/output`). `python3 main.py --selftest` audits the gate
length and every beat. Python 3 standard library only,
deterministic output.

MIT licensed; see `LICENSE`.
