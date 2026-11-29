class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        #essentially, we are trying to construct a subset where the sum of all elements in this subset is equal to half the total sum of the nums list. We can use DP to solve this, and a reasonable TLQ is: is this current element in the subset or not?
        total_sum = sum(nums)
        if total_sum % 2 == 1:
            return False
        half_sum = total_sum / 2
        
        memory = {}

        curSum = 0
        def dp(i, curSum):

            if i >= len(nums):
                return False

            if (i, curSum) in memory:
                return memory[(i, curSum)]

            new_sum = nums[i] + curSum
            if new_sum == half_sum:
                memory[(i, curSum)] = True
                return True
            if new_sum < half_sum:
                if dp(i+1, new_sum):
                    memory[(i, curSum)] = True
                    return True
            
            if dp(i+1, curSum):
                memory[(i, curSum)] = True
                return True
            
            memory[(i, curSum)] = False
            return False
        
        return dp(0, 0)
        
                

                
                
            
