class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort(key=abs, reverse=True)
        return abs(nums[0] * abs(nums[1]) *100000)