import pytest

from group_anagrams import Solution, SolutionCountKey


def normalize(groups):
    """Group order and order within a group are unspecified; sort both."""
    return sorted(sorted(group) for group in groups)


@pytest.fixture(params=[Solution, SolutionCountKey], ids=["sorted-key", "count-key"])
def solve(request):
    return request.param().groupAnagrams


# --- Normal cases: the given examples + mixed groups ---
@pytest.mark.parametrize(
    "strs, expected",
    [
        (["eat", "tea", "tan", "ate", "nat", "bat"],
         [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]),      # example 1
        ([""], [[""]]),                                          # example 2
        (["a"], [["a"]]),                                        # example 3
        (["abc", "bca", "xyz", "zyx", "cab"],
         [["abc", "bca", "cab"], ["xyz", "zyx"]]),
    ],
)
def test_normal(solve, strs, expected):
    assert normalize(solve(strs)) == normalize(expected)


# --- Boundary cases: duplicates, repeated letters, no matches ---
@pytest.mark.parametrize(
    "strs, expected",
    [
        (["aab", "aba", "baa"], [["aab", "aba", "baa"]]),        # same counts
        (["aab", "abb"], [["aab"], ["abb"]]),                    # counts differ
        (["abc", "def", "ghi"], [["abc"], ["def"], ["ghi"]]),    # no anagrams
        (["same", "same", "same"], [["same", "same", "same"]]),  # duplicates kept
        (["", "", "a"], [["", ""], ["a"]]),                      # empty strings group
    ],
)
def test_boundary(solve, strs, expected):
    assert normalize(solve(strs)) == normalize(expected)
