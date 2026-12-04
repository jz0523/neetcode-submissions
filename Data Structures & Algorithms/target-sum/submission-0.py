class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        #we have two cases: for each num, either add it or subtract it
        
        memory = {}

        def dp(i, curr_sum):

            if (i, curr_sum) in memory:
                return memory[(i, curr_sum)]

            if i == len(nums):
                if curr_sum == target:
                    memory[(i, curr_sum)] = 1
                    return 1
                else:
                    memory[(i, curr_sum)] = 0
                    return 0
            
            memory[(i, curr_sum)] = dp(i+1, curr_sum + nums[i]) + dp(i+1, curr_sum - nums[i])
            return memory[(i, curr_sum)]
        
        return dp(0, 0)
            