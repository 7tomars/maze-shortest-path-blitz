# maze-shortest-path-blitz

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/7tomars/maze-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/7tomars/maze-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

A fast Python 3.13 maze shortest-path solver. For every maze in the input
file it writes the number of moves in a shortest path from `S` to `E`, or
`-1` when `E` cannot be reached, one answer line per maze.

The search is a bidirectional breadth-first search over a flat grid: the
maze bytes are translated in one C-speed pass (wall/newline to 0, open to
1, `S` to 2, `E` to 3) and padded with wall rows, so neighbour moves are
plain index arithmetic with no bounds checks and no wrap-around. Each
level expands the smaller of the two frontiers, visited cells are marked
in place, and a frontier of a single cell is walked step by step down a
corridor without building a new list per level. A maze with no walls is
answered directly with the Manhattan distance.

## Run it

```sh
python3 main.py
```

The program reads the single file in `/input/` and writes the answers to
the matching file in `/output/`, as the bounty harness expects.

---

<sub>Entered on [make.fun](https://make.fun/?ref=xs6hh474&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
