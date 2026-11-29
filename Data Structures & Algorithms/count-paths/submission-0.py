class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memory = {}

        def dp(i, j):
            if (i, j) in memory:
                return memory[(i, j)]
            
            if i == m - 1:
                memory[(i, j)] = 1
                return memory[(i, j)]
            if j == n - 1:
                memory[(i, j)] = 1
                return memory[(i, j)]
            
            memory[(i, j)] = dp(i+1, j) + dp(i, j+1)

            return memory[(i, j)]
        
        return dp(0, 0)