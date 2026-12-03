class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        """
        :type flowerbed: List[int]
        :type n: int
        :rtype: bool
        """
        count = 0
        if n == 0:
            return True

        for i in range(len(flowerbed)):
            if i == 0 and flowerbed[i] == 0:
                if len(flowerbed) == 1 or flowerbed[i+1] == 0:
                    flowerbed[i] = 1
                    count += 1

            elif i == len(flowerbed)-1 and flowerbed[i] == 0:
                if flowerbed[i-1] == 0:
                    flowerbed[i] = 1
                    count += 1

            elif i != 0 and i != len(flowerbed)-1 and flowerbed[i] == 0:
                if flowerbed[i-1] == 0 and flowerbed[i+1] == 0:
                    flowerbed[i] = 1
                    count += 1

        if count >= n:
            return True
        else:
            return False
