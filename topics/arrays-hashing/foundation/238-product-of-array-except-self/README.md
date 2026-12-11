# 238 — Product of Array Except Self (Medium, foundation)

`answer[i]` = product of every element except `nums[i]`, no division, O(n).
Core idea: left-product × right-product, accumulated in two passes.

## Solutions
- [`product_of_array_except_self.py`](product_of_array_except_self.py) —
  Solution 1: explicit prefix/suffix arrays (readable);
  Solution 2: output array + running suffix (O(1) extra space).
  Summary and logic in the module docstring.
- [`test_product_of_array_except_self.py`](test_product_of_array_except_self.py) —
  pytest normal + boundary cases (zeros!), parametrized over both solutions.

## Tricks used
- [Prefix sums](../../../../tricks/prefix-sums.md) — precompute cumulative
  aggregates so range questions become O(1) lookups.
