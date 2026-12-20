class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        ans = 0
        n = len(nums)
        for i in range(n):
            maximum = nums[i]
            minimum = nums[i]
            for j in range(i, n):
                maximum = max(maximum, nums[j])
                minimum = min(minimum, nums[j])
                ans += maximum - minimum
        return ans
