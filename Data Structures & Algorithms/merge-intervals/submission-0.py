class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        intervals.sort()

        for i, interval in enumerate(intervals):
            curr_start = interval[0]
            curr_end = interval[1]

            if i == 0:
                res.append(interval)
            else:
                last = res.pop()
                last_end = last[1]
                if last_end >= curr_start:
                    last[1] = max(last_end, curr_end)
                    res.append(last)
                else:
                    res.append(last)
                    res.append(interval)
        
        return res
