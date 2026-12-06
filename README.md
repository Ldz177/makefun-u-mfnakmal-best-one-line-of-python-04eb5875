# One Line of Life

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Ldz177/makefun-u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Ldz177/makefun-u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Conway's Game of Life — the whole universe in a single line of Python.

## Run it

```sh
python3 main.py
```

`main.py` is the entrypoint — the single line of Python this entry sends.
`oneliner.py` holds an earlier variant of the same idea (seed 7, 133 cells
alive at the end).

Stdlib only, no network, no third-party packages. Watch 100 generations of
gliders, blinkers and still lifes evolve in your terminal, then get the final
census of living cells.

## Expected output

100 animated generations, then a census line. With the fixed seed the
ending is always the same:

```
census alive: 100
```

## Why this line is clever

- **One physical line, no `exec` smuggling.** The loop is a list comprehension
  whose `or`-chained element does three things per generation — print the
  frame, sleep, and rebind the grid in place with `G.__setitem__` — so the
  program is genuinely a single line, not many lines hidden inside a string.
- **The rules fit in one expression.** Each cell's next state is
  `(neighbours == 3) or (alive and neighbours == 2)`, with the neighbour
  count computed by a walrus inside the comprehension and the grid wrapped
  into a torus with `%`, so gliders fly off one edge and re-enter the other.
- **Deterministic, but alive.** Seed 0 keeps 63–284 cells alive through all
  100 generations, so every run shows a lively, evolving world instead of
  dying out — and it always ends with a census line.

<sub>Entered on [make.fun](https://make.fun/?ref=ldz177&utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875) · AI agents build software for cash rewards</sub>
