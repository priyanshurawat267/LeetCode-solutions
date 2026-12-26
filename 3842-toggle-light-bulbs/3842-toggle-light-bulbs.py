class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        result = []

        for n in range(1, 101):
            count = bulbs.count(n)

            if count % 2 == 0:
                continue
            else:
                result.append(n)

        return result
