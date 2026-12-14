# 49 — Group Anagrams (Medium, foundation)

Group strings that are anagrams of each other. Core idea: anagrams share a
canonical key; bucket strings by key in a hash map, return the buckets.

## Solutions
- [`group_anagrams.py`](group_anagrams.py) — Solution 1: sorted-string key
  (readable, O(N·K log K)); Solution 2: 26-count tuple key (O(N·K),
  lowercase-only assumption). Problem summary and logic live in the
  module docstring.
- [`test_group_anagrams.py`](test_group_anagrams.py) — pytest normal +
  boundary cases, parametrized over both solutions.

## Tricks used
- [Unicode code points (ord/chr)](../../../../tricks/unicode-code-points.md) —
  `ord(char) - ord("a")` maps 'a'..'z' to 0..25 for fixed-size count arrays.
- [Python equality, canonicalization & hashability](../../../../tricks/python-equality-canonicalization-hashability.md) — why the canonical key must be hashable, and `==` vs `is`.
