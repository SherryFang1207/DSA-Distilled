# DSA Distilled

My public, working notebook for a **comprehensive LeetCode retrain** — pattern
notes distilled for recall, plus the actual code I write each day. Built in
public during interview prep (Dec 2026), and kept as a reference afterwards.

## How to use this repo

- **New here?** Start with the roadmap below. Each topic folder has a
  `README.md` (the distilled pattern note: recognition signals, template,
  complexity, pitfalls) and `solutions/` with my Python solutions.
- **Reviewing under time pressure?** Read only the topic `README.md` files —
  they are written to be re-read in minutes.
- **Following along?** Clone it, pick a day from `daily/`, and solve the same
  set before reading my solutions.

```bash
git clone https://github.com/SherryFang1207/DSA-Distilled.git
cd DSA-Distilled
# solutions are plain Python 3, standard library only
python3 topics/arrays-hashing/solutions/two_sum.py
```

## Roadmap (retrain sprint, Dec 10–17 2026)

| Day | Focus | Status |
|-----|-------|--------|
| Dec 10 | Arrays & hashing, two pointers, sliding window | in progress |
| Dec 11 | Stack & queue, binary search, linked lists | planned |
| Dec 12 | Trees (DFS/BFS), heap / priority queue, tries | planned |
| Dec 13 | Graphs: BFS/DFS, union-find, topological sort, MST revisit | planned |
| Dec 14 | Dynamic programming (1D/2D), greedy, intervals, backtracking | planned |
| Dec 15 | Mixed timed mocks; weak-spot repair | planned |
| Dec 16 | Interview day (light review) | planned |
| Dec 17 | Interview day (morning warm-up) | planned |

Daily logs live in [`daily/`](daily/) — what I studied, what I solved, what
tripped me up, and what to revisit.

## Topics

- [`topics/arrays-hashing/`](topics/arrays-hashing/) — hash maps/sets, prefix sums, frequency counting
- [`topics/two-pointers-sliding-window/`](topics/two-pointers-sliding-window/) — opposite/same-direction pointers, fixed & variable windows
- [`Graph/Minimum-Spanning-Tree/`](Graph/Minimum-Spanning-Tree/) — MST in two forms: comprehensive + distilled (Kruskal, Prim, cut property)
- More topic folders land daily during the sprint (stack, binary search,
  linked lists, trees, heap, graphs, DP, greedy, intervals, backtracking).

## Note format

Every topic note follows the same shape (see
[`templates/topic-template.md`](templates/topic-template.md)):

1. **Recognition signals** — what in a problem statement points at this pattern
2. **Core idea** — in a few lines
3. **Template** — the reusable code skeleton
4. **Complexity** — and why
5. **Pitfalls** — the mistakes I actually made
6. **Problems** — solved set with links to code

Problem write-ups use
[`templates/problem-template.md`](templates/problem-template.md): approach
first, code second, complexity and edge cases always.

## Approach

For each topic: the core idea in a few lines, the algorithm, complexity, and
the patterns that signal when to apply it. Notes are distilled for recall
under interview pressure — comprehensive where the reasoning matters,
one-page where speed matters.

---

## Origin note

This repository was moved from my school GitHub account (ziqif-cmu-F25) to my
personal account to consolidate my work. The original commit history is
preserved intact; the retrain restructure was added on top in Dec 2026.
