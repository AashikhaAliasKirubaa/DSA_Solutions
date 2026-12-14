# Problem: Two Sum
# Link: https://leetcode.com/problems/two-sum/
# Pattern: brute force
# Approach:Pick each number with i, then check it against every number after it with j; 
# if the two add up to target, return both indexes
# Time: O(n^2)   Space: O(1)

class Solution(object):
    def twoSum(self, nums, target):
        for i in range(0,len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]+nums[j]==target:
                    return [i,j]  