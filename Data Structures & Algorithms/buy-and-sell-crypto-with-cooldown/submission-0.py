class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #TLQ: what is the move at a certain day

        memory = {}
        #memory keeps track the best profit starting at this day, condition on we either have the stock or not have the stock.

        def dp(i, status):

            if (i, status) in memory:
                return memory[(i, status)]
            
            if i >= len(prices):
                memory[(i, status)] = 0
                return 0
            
            #case 1: if we do not currently hold the stock, we can buy it
            curr_price = prices[i]
            case1 = dp(i+1, True) - curr_price if not status else 0

            #case2: we can sell the stock if we hold it, and increment day by 2 for cooldown
            case2 = dp(i+2, False) + curr_price if status else 0

            #case3: we can skip this day and move to the next day, keep the status
            case3 = dp(i+1, status)

            memory[(i, status)] = max(case1, case2, case3)
            return memory[(i, status)]
        
        return dp(0, False)
