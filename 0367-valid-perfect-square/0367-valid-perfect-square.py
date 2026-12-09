class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        left,right=0,num
        while left <= right:
            mid = (left+right) // 2
            target= mid*mid
            if target == num:
                return True
            elif target < num:
                left = mid + 1
            else:
                right = mid - 1
        return False