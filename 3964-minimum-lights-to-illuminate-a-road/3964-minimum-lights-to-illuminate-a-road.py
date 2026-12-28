class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        active = 0
        ans = 0
        i = 0

        while i < n:
            active += diff[i]

            if active == 0:
                ans += 1
                # Cover the next three positions
                for j in range(i + 1, min(i + 3, n)):
                    active += diff[j]
                i += 3
            else:
                i += 1

        return ans
        