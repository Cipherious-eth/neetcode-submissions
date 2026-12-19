class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        largest_sum = float('-inf')
        sum = 0
        for i in range(len(nums)):
            sum = max(nums[i],sum + nums[i])
            largest_sum = max(sum,largest_sum)

        
        return largest_sum
        
                    
                
        