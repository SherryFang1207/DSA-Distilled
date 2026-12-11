# 560 — Subarray Sum Equals K (Medium, advanced)

Count contiguous subarrays summing to exactly `k`. Negatives allowed,
so sliding window is out — the sum isn't monotonic.

## Solutions
- [`subarray_sum_equals_k.py`](subarray_sum_equals_k.py) —
  Solution 1: one pass, prefix-sum frequency map, O(n);
  Solution 2: explicit prefix array + all pairs, O(n²), kept as the
  stepping stone Solution 1 is derived from.
  Summary and logic in the module docstring.
- [`test_subarray_sum_equals_k.py`](test_subarray_sum_equals_k.py) —
  pytest normal + boundary cases, parametrized over both solutions.

## Tricks used
- [Prefix sums](../../../../tricks/prefix-sums.md) — prefix + hash map
  counts subarrays in O(n).

## What we learned
- **Reframe counting as lookup.** "How many subarrays ending here sum to
  k?" becomes "how many earlier prefix sums equal `running - k`?" The
  algebra (`prefix[r] - prefix[l] == k`) is the whole solution; the code
  is bookkeeping. This is the general move: when a condition is a
  difference of two cumulative values, a hash map over past cumulatives
  turns O(n²) pair-checking into O(n).
- **The empty prefix is a real prefix.** Seeding `{0: 1}` is not a hack;
  it represents the subarray that starts at index 0. Forgetting it is
  the classic silent bug — examples still pass if no answer touches
  index 0, which is why the tests include `[5], k=5`.
- **Order inside the loop is semantics.** Query first, then insert.
  Inserting first would count the empty subarray when `k == 0`.
- **Negatives kill sliding window.** Window techniques need monotonicity
  ("growing the window only increases the sum"). Spotting *why* a
  familiar pattern doesn't apply is as interview-valuable as applying it.
- **The O(n²) version earns its place.** Official Approach 2 (cumulative
  sum + pairs) looks like a dead end, but it's the derivation: the inner
  loop searching for `prefix[start] == prefix[end] - k` is precisely
  what the frequency map replaces. Recording both shows the path, not
  just the destination.
- Variants to revisit: 974 (mod-k prefixes), 523 (earliest index),
  525 (0→-1 transform), 1248 (odd-count prefixes).
