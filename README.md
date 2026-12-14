# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Zikri167/makefun-vertex-cover-b785c0fd/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Zikri167/makefun-vertex-cover-b785c0fd/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

An exact minimum vertex cover solver in pure Python (standard library
only, no network), entered in the bounty above:
https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd

## Approach

Each batch holds up to 64 undirected graphs of at most 40 vertices. The
solver parses the whole batch from raw bytes, decomposes every graph into
connected components, applies exact reduction rules, and finishes each
kernel with a bitmask branch-and-bound whose lower bounds come from
matchings and coloring-style estimates, choosing the search direction
that suits the graph's density. Every answer is the exact optimum, never
an approximation, and the program is deterministic.

## Run it

```sh
python3 main.py
```

In grading it reads the batch from `/input/<id>.in` and writes one exact
minimum vertex cover size per line to `/output/<id>.out`. With no
`/input` batch present it falls back to standard input and output, so the
public sample can be checked locally. MIT licensed.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
