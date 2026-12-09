# maze-blitz-solver

[![make.fun · 64-Maze Blitz](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/WaterRainCat/maze-blitz-solver/rank.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/WaterRainCat/maze-blitz-solver/reward.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast Python 3.13 exact shortest-path solver for batches of grid mazes.
For each maze it prints the fewest 4-directional steps from `S` to `E`,
or `-1` when `E` cannot be reached. Entry for the make.fun bounty
[64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

## Run it

File mode (how the grader runs it — one batch per run):

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

It reads the single `<id>.in` file in the input directory and writes
`<id>.out` to the output directory. Without those variables it defaults
to `/input` and `/output` when `/input` holds a file.

Stdin/stdout fallback (the listing's free-sample check):

```sh
python3 main.py < sample.txt
```

## Input format

```
T
R C
< R lines of C characters: '.' open, '#' wall, 'S' start, 'E' exit >
... (T mazes)
```

Output: one line per maze, the shortest distance or `-1`.

## Algorithm

Bidirectional breadth-first search over a flat grid padded with walls,
so neighbour lookups need no bounds checks. Two frontiers expand level
by level, always the smaller one first, and stop as soon as they touch.
One int array holds both sides' distances (positive from `S`, negative
from `E`). Standard library only, no network.

On the public practice test (40 mazes, ~212,000 cells) it runs in about
0.05 s wall time on this machine, well inside the 0.75 s per-test cap.

---

<sub>Entered on [make.fun](https://make.fun/?ref=rn91z3qq&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
