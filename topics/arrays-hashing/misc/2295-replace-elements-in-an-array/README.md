# 2295 — Replace Elements in an Array (Medium, misc)

Daily question 2026-12-10. `nums` holds distinct values; each operation
`[old, new]` replaces the element equal to `old` with `new` (old guaranteed
present, new guaranteed absent). Return the final array.

Core idea: hash map value → index, so each replacement is O(1).
Invariant: `index_of[v]` is v's current position; `pop(old)` keeps the
invariant exact instead of leaving a stale entry.

## Solutions
- [`replace_elements_in_an_array.py`](replace_elements_in_an_array.py) —
  forward simulation with value→index map. Problem summary and logic in
  the module docstring. (Editorial's reverse-traversal variant noted in
  the daily log: resolve final values first when operations chain.)
- [`test_replace_elements_in_an_array.py`](test_replace_elements_in_an_array.py) —
  pytest normal + boundary cases.

## Tricks used
- None yet — plain hash-map indexing. See the [tricks index](../../../../tricks/README.md).
