# IDEA.md — maze-blitz-solver

## The problem

Given a batch of up to 64 grid mazes (each up to 120×120, at most 250,000
cells per test), output the shortest 4-directional path length from `S`
to `E` per maze, or `-1` if unreachable. Each hidden test must finish in
under 0.75 s wall time including Python start-up, and among all entries
that pass every hidden test the least CPU time wins. So the solver must be
both exactly correct and as fast as plain Python allows.

## Design

- **Bidirectional BFS.** Two frontiers grow from `S` and `E` at the same
  time, always expanding the smaller one first, and stop the moment they
  touch. On open grids this roughly halves the explored area versus a
  one-sided search; when `S` or `E` is trapped in a small walled pocket
  (a case the hidden tests explicitly include), only that pocket is
  explored from that side instead of the whole open area.
- **Flat padded grid.** Each maze is copied once into a flat byte array
  with a one-cell wall border, so neighbour indices are just `i ± 1` and
  `i ± width` with no bounds checks and no row/column arithmetic in the
  hot loop.
- **One distance array for both sides.** A single int list stores
  positive distances from `S` and negative distances from `E`; a cell
  whose sign flips means the frontiers met, and the answer is the sum of
  the two partial distances. No sets, dicts or coordinate tuples anywhere
  in the search.
- **File I/O first, stdin/stdout as fallback.** The grader mounts
  `/input/<id>.in` and reads `/output/<id>.out` (honouring
  `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`); the listing's free-sample
  check instead pipes stdin/stdout, so when no input directory exists
  the program reads stdin and prints answers. Both paths share one
  `solve()`.

## What was rejected

- One-sided BFS with `collections.deque` (v1): correct, but explores the
  whole reachable area even when the path is short; ~40% slower on the
  practice test.
- A* / greedy search: not exact in general, and the heuristic bookkeeping
  costs more per cell than plain BFS here.
- Precomputing anything per maze beyond the padded copy: the copy is
  already the cheapest representation; extra passes only add time.
