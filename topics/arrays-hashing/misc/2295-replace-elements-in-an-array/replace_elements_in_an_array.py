"""LeetCode 2295 — Replace Elements in an Array (Medium)

Summary (my words): nums holds distinct values. Each operation [old, new]
replaces the element equal to old with new; old is guaranteed present and
new guaranteed absent at that moment. Return the final array.

Pattern: hash map value -> index, so each replacement is O(1) instead of
an O(n) scan. Invariant: index_of[v] is v's current position in nums,
valid because values stay distinct throughout.

Time O(n + m), space O(n). Note: mutates nums in place.
"""


class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        index_of = {value: i for i, value in enumerate(nums)}

        for old, new in operations:
            i = index_of.pop(old)
            nums[i] = new
            index_of[new] = i

        return nums
