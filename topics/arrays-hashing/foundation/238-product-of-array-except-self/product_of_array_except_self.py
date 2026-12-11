"""LeetCode 238 — Product of Array Except Self (Medium)

Summary (my words): return an array where answer[i] is the product of
every element except nums[i]. No division allowed, O(n) time required.

Core idea: answer[i] = (product of everything left of i) *
(product of everything right of i). Two passes accumulate those.
See ../../../../tricks/prefix-sums.md for the general pattern.

Solution 1 (primary, readability): explicit prefix and suffix arrays.
Solution 2 (follow-up): reuse the output array for prefixes, then sweep
right-to-left with a running suffix product — O(1) extra space
(output array doesn't count, per the problem statement).

Interview note: mention the division approach only to reject it —
a single zero breaks it, two zeros break it differently.
"""


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        prefix = [1] * n  # prefix[i] = product of nums[:i]
        for i in range(1, n):
            prefix[i] = prefix[i - 1] * nums[i - 1]

        suffix = [1] * n  # suffix[i] = product of nums[i+1:]
        for i in range(n - 2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i + 1]

        return [prefix[i] * suffix[i] for i in range(n)]


class SolutionConstantSpace:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        answer = [1] * len(nums)
        for i in range(1, len(nums)):
            answer[i] = answer[i - 1] * nums[i - 1]

        suffix_product = 1
        for i in range(len(nums) - 1, -1, -1):
            answer[i] *= suffix_product
            suffix_product *= nums[i]
        return answer
