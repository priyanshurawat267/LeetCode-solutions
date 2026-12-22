class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
        arr = sorted(freq.values(), reverse=True)
        ans = 0
        for i in range(k, len(arr)):
            ans += arr[i]
        return ans