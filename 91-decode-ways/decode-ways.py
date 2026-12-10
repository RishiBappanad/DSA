class Solution:
    def numDecodings(self, s: str) -> int:

        if len(s) == 1 and s[0] == '0':
            return 0
        dp = [0] * (len(s) + 1)
        dp[-1] = 1
        dp[-2] = 1 if s[-1] != '0' else 0
        for i in range(len(dp) - 3, -1, -1):
            if s[i] == '0':
                continue
            if s[i] == '1' or (s[i] == '2' and int(s[i + 1]) < 7):
                dp[i] = dp[i + 2]
            dp[i] += dp[i + 1]
        print(dp)
        return dp[0]


