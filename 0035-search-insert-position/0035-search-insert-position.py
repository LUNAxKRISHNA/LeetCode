class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left,right=0,len(nums)-1
        while left <= right:
            mid = (right-left)//2+left
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        if left>target:
            return left
        else:
            return right+1