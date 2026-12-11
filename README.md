# u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/gemarizkyu/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/gemarizkyu/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast Kruskal minimum-spanning-tree solver in pure Python 3.13 (standard library only), built for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty.

The program reads one undirected weighted graph from `/input/<id>.in` and writes the total weight of its minimum spanning tree — or `-1` when the graph is not connected — to `/output/<id>.out`. Under the process driver the same paths come from `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`.

How it stays fast: the input is parsed with one `map(int, data.split())`; edges are ordered with an index permutation sorted by weight (`sorted(range(m), key=ws.__getitem__)`), which sorts plain ints and never builds a tuple per edge; union-find uses path halving plus union by size with the find inlined in the hot loop; the loop stops as soon as `n - 1` tree edges are taken. Weights are exact Python integers (up to 2^62 − 1 per edge, totals past 2^63), so no precision is ever lost.

Local grade (kit grader, process driver, Python 3.13): **100/100, 7/7 public examples pass**. Practice test (~17,600 vertices, 50,600 edges) runs in ~0.11 s against a 1.5 s cap; a synthetic 50,000-vertex / 100,000-edge graph runs in ~0.25 s against the 1.05–1.28 s hidden-test caps.

## Run it

```sh
python3.13 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
