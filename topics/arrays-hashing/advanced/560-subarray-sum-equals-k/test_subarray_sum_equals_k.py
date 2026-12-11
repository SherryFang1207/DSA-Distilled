import pytest

from subarray_sum_equals_k import Solution, SolutionPrefixPairs


@pytest.fixture(params=[Solution, SolutionPrefixPairs],
                ids=["prefix-hashmap", "prefix-pairs"])
def solve(request):
    return request.param().subarraySum


# --- Normal cases ---
@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([1, 1, 1], 2, 2),        # example 1
        ([1, 2, 3], 3, 2),        # example 2: [1,2] and [3]
        ([1, 2, 1, 2, 1], 3, 4),  # overlapping matches
    ],
)
def test_normal(solve, nums, k, expected):
    assert solve(nums, k) == expected


# --- Boundary cases: negatives and zeros break window intuition ---
@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([1, -1, 0], 0, 3),       # [1,-1], [0], [1,-1,0]
        ([0, 0, 0], 0, 6),        # every subarray: 3*4/2
        ([5], 5, 1),              # single element, match (empty-prefix seed)
        ([5], 3, 0),              # single element, no match
        ([-1, -1, 1], 0, 1),      # only [-1, 1] at the end
        ([3, 4, 7, 2, -3, 1, 4, 2], 7, 4),  # mixed signs
    ],
)
def test_boundary(solve, nums, k, expected):
    assert solve(nums, k) == expected
