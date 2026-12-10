import random

import pytest

from replace_elements_in_an_array import Solution


@pytest.fixture
def solve():
    return Solution().arrayChange


# --- Normal cases: the given examples + chained replacements ---
@pytest.mark.parametrize(
    "nums, operations, expected",
    [
        ([1, 2, 4, 6], [[1, 3], [4, 7], [6, 1]], [3, 2, 7, 1]),   # example 1
        ([1, 2], [[1, 3], [2, 1], [3, 2]], [2, 1]),               # example 2
        ([1, 2, 3], [[1, 4], [4, 5], [5, 6]], [6, 2, 3]),         # chain on one slot
    ],
)
def test_normal(solve, nums, operations, expected):
    assert solve(list(nums), operations) == expected


# --- Boundary cases: smallest inputs, ends of the array ---
@pytest.mark.parametrize(
    "nums, operations, expected",
    [
        ([7], [[7, 9]], [9]),                          # single element
        ([1, 2, 3], [[1, 9]], [9, 2, 3]),              # replace first
        ([1, 2, 3], [[3, 9]], [1, 2, 9]),              # replace last
        ([1, 2], [[1, 3], [2, 1]], [3, 1]),            # removed value reintroduced
    ],
)
def test_boundary(solve, nums, operations, expected):
    assert solve(list(nums), operations) == expected

