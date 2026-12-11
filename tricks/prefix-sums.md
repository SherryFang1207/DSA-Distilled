# Trick: prefix sums (and prefix aggregates)

Precompute cumulative sums once, then any subarray sum is one subtraction:

```python
prefix = [0]
for x in nums:
    prefix.append(prefix[-1] + x)
# sum of nums[l:r] == prefix[r] - prefix[l]
```

The leading 0 is the empty prefix; it makes edge ranges uniform
(no special case for l == 0).

## The upgrade that matters: prefix + hash map
Counting subarrays with sum k: a subarray ending at i sums to k iff some
earlier prefix equals `prefix[i] - k`. Count how often each prefix value
has been seen, in one pass — O(n) instead of O(n^2):

```python
seen = {0: 1}          # empty prefix, seen once
running = 0
count = 0
for x in nums:
    running += x
    count += seen.get(running - k, 0)
    seen[running] = seen.get(running, 0) + 1
```

Seed `{0: 1}` is the step everyone forgets: it counts subarrays that
start at index 0.

## Variants
- Prefix products / left-right passes (238): same idea, multiplication,
  both directions.
- Mod-k prefixes (974, 523): store `running % k`; equal remainders mean
  the subarray between them is divisible by k.
- Transformed values (525): map 0 -> -1, then "equal 0s and 1s" becomes
  "subarray sum 0".

## Pitfalls
- Forgetting the empty-prefix seed.
- Updating `seen` before querying (counts the empty subarray / itself).
- Negative remainders in languages where % can go negative (Python's
  % is already non-negative for positive k).

## Seen in
- 238 Product of Array Except Self (prefix/suffix products)
- 560 Subarray Sum Equals K (prefix + frequency map)
