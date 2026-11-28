# ======================================
# LeetCode Problem: find minimum in rotated sorted array
# Language: python3
# Link: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
# Synced by: LinkCode
# Date: 11/29/2026, 2:56:00 AM
# ======================================


class Solution:
    def findMin(self, nums: list[int]) -> int:
        minimum = nums[0]
        for num in nums:
            if num < minimum:
                minimum = num
        return minimum