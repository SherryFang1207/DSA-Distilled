"""LeetCode 49 — Group Anagrams (Medium)

Summary (my words): given a list of strings, group together the ones that
are anagrams of each other (same letters, same counts, any order).
Groups and their contents may be returned in any order.

Core idea: anagrams share a canonical key. Compute the same key for every
string, bucket strings by key in a hash map, return the buckets.
The only design choice is what the key is:

Solution 1 (primary, readability): the sorted string itself.
    "eat" -> "aet", "tea" -> "aet". Obvious at a glance.
    Time O(N * K log K), space O(N * K).  N strings, max length K.

Solution 2 (optimization): a 26-entry letter-count tuple.
    "eat" -> (1, 0, 0, 0, 1, ..., 1, 0). Avoids the sort.
    Time O(N * K), space O(N * K).
    Trick used: ord(char) - ord("a") maps 'a'..'z' to 0..25.
    See ../../../../tricks/char-counting-with-ord.md

Interview note: state Solution 1 first (correct + clear), then offer
Solution 2 as the optimization and name its assumption (lowercase a-z
only). That ordering shows judgment, not just knowledge.
"""

from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups: dict[str, list[str]] = defaultdict(list)
        for s in strs:
            key = "".join(sorted(s))
            groups[key].append(s)
        return list(groups.values())


class SolutionCountKey:
    """Same bucketing, count-tuple key. Assumes lowercase English letters."""

    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups: dict[tuple[int, ...], list[str]] = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for char in s:
                count[ord(char) - ord("a")] += 1
            groups[tuple(count)].append(s)
        return list(groups.values())
