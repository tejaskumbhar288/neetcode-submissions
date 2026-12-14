class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp = {}
        n = len(cost) - 1

        def climb(n):
            if n <= 1:
                return cost[n]

            if n in dp:
                return dp[n]

            dp[n] = cost[n] + min(climb(n-1), climb(n-2))

            return dp[n]

        return min(climb(n), climb(n-1))