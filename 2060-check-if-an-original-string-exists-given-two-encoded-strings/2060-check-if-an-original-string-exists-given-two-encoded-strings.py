class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """

        n = len(s1)
        m = len(s2)

        memo = {}

        def dfs(i, j, diff):

            if (i, j, diff) in memo:
                return memo[(i, j, diff)]

            if i == n and j == m:
                return diff == 0

            # Process s1 digits
            if i < n and s1[i].isdigit():

                num = 0

                for k in range(i, min(i + 3, n)):

                    if not s1[k].isdigit():
                        break

                    num = num * 10 + int(s1[k])

                    if dfs(k + 1, j, diff + num):
                        memo[(i, j, diff)] = True
                        return True

            # Process s2 digits
            if j < m and s2[j].isdigit():

                num = 0

                for k in range(j, min(j + 3, m)):

                    if not s2[k].isdigit():
                        break

                    num = num * 10 + int(s2[k])

                    if dfs(i, k + 1, diff - num):
                        memo[(i, j, diff)] = True
                        return True

            # s1 has extra hidden characters
            if diff > 0:

                if j < m and not s2[j].isdigit():

                    if dfs(i, j + 1, diff - 1):
                        memo[(i, j, diff)] = True
                        return True

            # s2 has extra hidden characters
            elif diff < 0:

                if i < n and not s1[i].isdigit():

                    if dfs(i + 1, j, diff + 1):
                        memo[(i, j, diff)] = True
                        return True

            # Compare characters
            else:

                if i < n and j < m:

                    if s1[i] == s2[j]:

                        if dfs(i + 1, j + 1, diff):
                            memo[(i, j, diff)] = True
                            return True

            memo[(i, j, diff)] = False
            return False

        return dfs(0, 0, 0)