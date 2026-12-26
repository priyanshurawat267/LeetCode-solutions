class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m, n = len(grid), len(grid[0])

        def count(rows):
            total = 0
            prev = [0] * (n + 2)

            for row in rows:
                curr = [0] * (n + 2)

                for j in range(n):
                    if row[j] == 1:
                        curr[j + 1] = 1 + min(
                            prev[j], prev[j + 1], prev[j + 2]
                        )
                        total += curr[j + 1] - 1

                prev = curr

            return total

        return count(reversed(grid)) + count(grid)

        