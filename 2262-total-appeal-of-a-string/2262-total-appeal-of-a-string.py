class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last = [-1] * 26
        ans = 0
        total = 0

        for i in range(len(s)):
            ch = ord(s[i]) - ord('a')
            
            total += i - last[ch]
            ans += total
            last[ch] = i

        return ans