class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        dp = [0] * (max(startTime) + 1)
        jobs = []
        start = {} #start -> end, cost
        def get(val):
            if val >= len(dp):
                return 0
            return dp[val]
        for i in range(len(startTime)):
            j = startTime[i]
            if j not in start:
                start[j] = []
            start[j].append((profit[i], endTime[i]))
        for i in range(len(dp) - 1, -1, -1):
            if i in start:
                best = 0
                for j in start[i]:
                    val, end = j[0], j[1]
                    best = max(best, get(end) + val)
                dp[i] = max(best, get(i + 1))
            else:
                dp[i] = get(i + 1)
        return dp[0]
