import pytest

from product_of_array_except_self import Solution, SolutionConstantSpace


@pytest.fixture(params=[Solution, SolutionConstantSpace],
                ids=["prefix-suffix", "constant-space"])
def solve(request):
    return request.param().productExceptSelf


# --- Normal cases ---
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 2, 3, 4], [24, 12, 8, 6]),         # example 1
        ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),   # example 2: one zero
        ([2, 3], [3, 2]),                        # smallest input
    ],
)
def test_normal(solve, nums, expected):
    assert solve(nums) == expected


# --- Boundary cases: zeros are where division-based thinking dies ---
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([0, 0], [0, 0]),             # two zeros: everything is 0
        ([0, 5], [5, 0]),             # zero at the edge
        ([-2, -3, -4], [12, 8, 6]),   # all negatives
        ([1, 1, 1, 1], [1, 1, 1, 1]), # identity elements
    ],
)
def test_boundary(solve, nums, expected):
    assert solve(nums) == expected
