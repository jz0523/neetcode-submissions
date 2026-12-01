class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        #TLQ to ask: should we match the current last two char of the two strings

        memory = {}
        #memory[(i, j)] gives the longest common subsequence acquired at the ith char of text1 and jth char of text2

        def dp(i,j):
            if (i, j) in memory:
                return memory[(i, j)]
            
            if i < 0 or j < 0:
                memory[(i ,j)] = 0
                return 0
            
            #we have three options: 
            #if two chars match then we can increase count by 1, and decrement both index, or we can just decrement i, or we can just decrement j.

            #case 1
            c1, c2 = text1[i], text2[j]
            if c1 == c2:
                case1 = 1 + dp(i-1, j-1)
            else:
                case1 = 0
            
            #case 2
            case2 = dp(i-1, j)

            #case3
            case3 = dp(i, j-1)

            memory[(i, j)] = max(case1, case2, case3)
            return memory[(i, j)]
        
        return dp(len(text1) - 1, len(text2) - 1)


