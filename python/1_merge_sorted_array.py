# =========================================================================================================================
# https://leetcode.com/problems/merge-sorted-array/description/
#
# Example 1:
#
# Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
# Output: [1,2,2,3,5,6]
# Explanation: The arrays we are merging are [1,2,3] and [2,5,6].
# The result of the merge is [1,2,2,3,5,6] with the underlined elements coming from nums1.
# Example 2:
#
# Input: nums1 = [1], m = 1, nums2 = [], n = 0
# Output: [1]
# Explanation: The arrays we are merging are [1] and [].
# The result of the merge is [1].
# Example 3:
#
# Input: nums1 = [0], m = 0, nums2 = [1], n = 1
# Output: [1]
# Explanation: The arrays we are merging are [] and [1].
# The result of the merge is [1].
# Note that because m = 0, there are no elements in nums1. The 0 is only there to ensure the merge result can fit in nums1.
# =========================================================================================================================

from typing import List


def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> List:
    # Do not return anything, modify nums1 in-place instead.
    midx = m - 1
    nidx = n - 1
    right = m + n - 1

    while nidx >= 0:
        if midx >= 0 and nums1[midx] > nums2[nidx]:
            nums1[right] = nums1[midx]
            midx -= 1
        else:
            nums1[right] = nums2[nidx]
            nidx -= 1

        right -= 1

    return nums1


print(merge([7, 8, 9, 0, 0, 0], 3, [2, 5, 6], 3))

# Other solution


def merge2(nums1: List[int], m: int, nums2: List[int], n: int) -> List:
    # Do not return anything, modify nums1 in-place instead.
    nums1[m:] = nums2
    nums1.sort()

    return nums1


print(merge2([7, 8, 9, 0, 0, 0], 3, [2, 5, 6], 3))
