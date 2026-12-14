# Problem: Maximum Consecutive Ones
# Link: https://leetcode.com/problems/max-consecutive-ones/
# Pattern: traversal with a counter + a best so far variable
# Approach: Traverse the array and keep track of the current count of consecutive ones 
# and the maximum count seen so far
# Time: O(n)   Space: O(1)


class Solution:
    def findMaxConsecutiveOnes(self, nums):
        count=0
        maxcount=0
        for x in nums:
            if x==1:
                count=count+1
            if count>maxcount:
                    maxcount=count
            elif x==0:
                count=0     

        return maxcount                   

 
        
        