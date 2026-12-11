"""LeetCode 560 — Subarray Sum Equals K (Medium)

Summary (my words): count the contiguous subarrays whose elements sum
to exactly k. Values can be negative, so sliding window does not apply
(the sum is not monotonic as the window grows).

Core idea: subarray sum = difference of two prefix sums.
nums[l:r] sums to k  iff  prefix[r] - prefix[l] == k
                     iff  prefix[l] == prefix[r] - k.
So counting subarrays ending at each position becomes: how many earlier
prefix sums equal (current prefix - k)? A hash map answers in O(1).
See ../../../../tricks/prefix-sums.md

Solution 1 (primary): one pass, frequency map of prefix sums seen.
    Time O(n), space O(n).
    Two details carry the correctness:
    - Seed {0: 1}: the empty prefix, so subarrays starting at index 0 count.
    - Query before inserting the current prefix, so a subarray is never
      counted against itself (matters when k == 0).

Solution 2 (stepping stone): build the prefix array, check all pairs.
    Time O(n^2), space O(n). Kept because it is where Solution 1 comes
    from: the inner loop is exactly the lookup the hash map replaces.
"""

from collections import Counter


class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        prefix_freq: Counter[int] = Counter({0: 1})  # empty prefix
        running_sum = 0
        count = 0
        for num in nums:
            running_sum += num
            count += prefix_freq[running_sum - k]
            prefix_freq[running_sum] += 1
        return count


class SolutionPrefixPairs:
    """O(n^2): explicit prefix array + all start/end pairs."""

    def subarraySum(self, nums: list[int], k: int) -> int:
        prefix = [0]
        for num in nums:
            prefix.append(prefix[-1] + num)

        count = 0
        for start in range(len(prefix)):
            for end in range(start + 1, len(prefix)):
                if prefix[end] - prefix[start] == k:
                    count += 1
        return count
