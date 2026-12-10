# Two Pointers & Sliding Window — distilled

## Recognition signals
- Sorted array + pair/triplet target → opposite-direction pointers.
- "Longest/shortest subarray/substring with condition" → sliding window.
- In-place removal / partitioning → same-direction (slow/fast) pointers.
- Fixed-size window aggregate → slide and update incrementally.

## Core idea
Maintain a window `[left, right]` and an invariant about its contents.
Expand `right` to include more; move `left` only when the invariant breaks.
Each index enters and leaves the window once → O(n).

## Template
```python
left = 0
window = {}  # state describing nums[left:right+1]
for right, x in enumerate(nums):
    # add x to window state
    while window_violates_condition():
        # remove nums[left] from state
        left += 1
    ans = max(ans, right - left + 1)
```

## Complexity
- Time O(n) amortized, space O(window state).

## Pitfalls
- Shrinking with `if` instead of `while` when one step isn't enough.
- Updating the answer before/after restoring the invariant (order matters
  for longest vs. shortest variants).
- Forgetting that two-pointer pair search needs sorted input — sorting
  destroys original indices.

## Problems solved
| Problem | Difficulty | Key trick | Code |
|---------|-----------|-----------|------|
| (landing today) | | | |
