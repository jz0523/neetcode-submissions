class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        #we make decisions on where to split, keep track which string the last split is for.
        #keep track two indices i and j for s1 and s2, and derive k = i + j in s3

        if len(s1) + len(s2) != len(s3):
            return False
        
        memory = {}
        #memory[(i, j)] stores whether the s3 at index k=i+j can be formed by chars in the first ith and jth in s1 and s2

        def dp(i, j):

            if (i, j) in memory:
                return memory[(i, j)]
            
            if i+j == len(s3):
                return True

            k = i + j
            char = s3[k]
            
            case1 = i < len(s1) and char == s1[i] and dp(i+1, j)
            case2 = j < len(s2) and char == s2[j] and dp(i, j+1)
            memory[(i, j)] = case1 or case2
            return memory[(i, j)]
        
        return dp(0, 0)
            
