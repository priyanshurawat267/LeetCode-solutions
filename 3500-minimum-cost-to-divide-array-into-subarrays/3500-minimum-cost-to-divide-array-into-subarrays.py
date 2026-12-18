class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)

        prefix = [0] * (n + 1)
        total = [0] * (n + 1)

        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]
            total[i + 1] = total[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):
                extra = k * total[n]

                if j > 0:
                    extra -= k * total[j]

                current = (
                    prefix[i] * (total[i] - total[j])
                    + extra
                )

                dp[i] = min(
                    dp[i],
                    dp[j] + current
                )
        return dp[n]