# Problem: linear search
# Link: https://takeuforward.org/practice/dsa/linear-search
class Solution:
    def linearSearch(self, nums, target):
        for i in range(len(nums)):
            if nums[i] == target:
                return i
        return -1        