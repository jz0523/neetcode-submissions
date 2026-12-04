class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memory = {}
        #memory stores the number of ways to reach the target using all the coins starting at this coin and with the curr target

        def dp(i, curr_money):
            
            if (i, curr_money) in memory:
                return memory[(i, curr_money)]

            if i >= len(coins):
                return 0

            if curr_money == amount:
                return 1

            if curr_money > amount:
                return 0


            #two decisions to make: either include this current coin or skip this current coin
            memory[(i, curr_money)] = dp(i, curr_money+coins[i]) + dp(i+1, curr_money)
            return memory[(i, curr_money)]
        
        return dp(0, 0)



