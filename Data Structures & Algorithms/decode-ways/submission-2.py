class Solution:
    def numDecodings(self, s: str) -> int:
        memo = {}

        def dfs(i):
            #if string is completely consumed
            if i == len(s):
                return 1

            #string cannot start with 0
            if s[i] == '0':
                return 0

            if i in memo:
                return memo[i]

            #taking one number
            ways = dfs(i+1)

            #taking two numbers if possible
            if (i+1) < len(s) and 10 <= int(s[i:i+2]) <= 26:
                ways += dfs(i+2)

            memo[i] = ways
            return ways

        return dfs(0)