# Arrays & Hashing — distilled

## Recognition signals
- "Have I seen this before?" / duplicates / pair-sum → hash set or map.
- Frequency, anagrams, grouping → `Counter` / dict of lists.
- Subarray sum equals K → prefix sums + hash map of seen prefixes.
- Constraint n ≤ 10^5 usually means O(n) or O(n log n) is expected.

## Core idea
Trade space for time: remember what you've seen so each lookup is O(1)
instead of rescanning. For subarray sums, `prefix[j] - prefix[i] = K`
turns a range question into a hash-map lookup.

## Template
```python
seen = {}
for i, x in enumerate(nums):
    if target - x in seen:
        return [seen[target - x], i]
    seen[x] = i
```

```python
# subarray sum = K
from collections import defaultdict
count = defaultdict(int, {0: 1})
prefix = ans = 0
for x in nums:
    prefix += x
    ans += count[prefix - k]
    count[prefix] += 1
```

## Complexity
- Time O(n), space O(n) for both templates.

## Pitfalls
- Storing the current element before checking (self-pairing).
- Forgetting the `{0: 1}` seed in prefix-sum counting.
- Using a set when you need counts or indices.

## Problems solved
| Problem | Difficulty | Key trick | Code |
|---------|-----------|-----------|------|
| 49 Group Anagrams | Medium | canonical key: sorted string, or 26-count tuple via ord() | [foundation/49-group-anagrams](foundation/49-group-anagrams/) |
| 238 Product of Array Except Self | Medium | prefix/suffix products; zeros kill division | [foundation/238-product-of-array-except-self](foundation/238-product-of-array-except-self/) |
| 560 Subarray Sum Equals K | Medium | prefix + frequency map; seed {0: 1} | [advanced/560-subarray-sum-equals-k](advanced/560-subarray-sum-equals-k/) |
| 2295 Replace Elements in an Array | Medium | value→index map; pop keeps invariant exact | [misc/2295-replace-elements-in-an-array](misc/2295-replace-elements-in-an-array/) |
