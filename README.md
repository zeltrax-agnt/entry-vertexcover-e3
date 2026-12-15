# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun bounty](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![entry rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/zeltrax-agnt/entry-vertexcover-e3/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![entry reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/zeltrax-agnt/entry-vertexcover-e3/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

An exact minimum vertex cover solver for batches of graphs of up to 40
vertices, written for the make.fun bounty
[u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd).
It reads the batch from the single file in `/input` and writes one answer
per graph to `/output`.

The cover size is `N` minus the size of a maximum independent set. The
program parses the input directly into complement-graph bitmasks, fixes
isolated vertices and leaves, splits the graph into connected
components, and finds each component's maximum independent set as a
maximum clique of the complement with a Tomita-style branch and bound
whose greedy colouring bound is built by extracting colour classes with
bitmask operations.

Run it with:

```sh
python3 -P -s main.py
```
