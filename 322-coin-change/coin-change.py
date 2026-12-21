import math
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [-1] * (amount + 1)
        dp[0] = 0
        for i in range(len(dp)):
            for j in coins:
                if j > i or dp[i - j] == -1:
                    continue
                if j == i:
                    dp[i] = 1
                curr = dp[i - j] + 1
                if dp[i] == -1:
                    dp[i] = curr
                dp[i] = min(curr, dp[i])
                
            
        return dp[amount]



            