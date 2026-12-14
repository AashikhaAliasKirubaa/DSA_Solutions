
# Problem: Rotate Array
# Link: https://leetcode.com/problems/rotate-array/description/
# Time: O(n)   Space: O(1) 
class Solution(object):
    def rotate(self, nums, k):
        n=len(nums)
        k=k%n
        k=n-k  
        #right by k = left by k+1
        temp=nums[:k]
        for i in range(k,n):
            nums[i-k]=nums[i]
        for j in range(len(temp)):
            nums[n-k+j]=temp[j]
        return nums    
