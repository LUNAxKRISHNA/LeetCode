class Solution:
    def sortColors(self, nums: list[int]) -> None:
        for i in range(0,len(nums)):
            for j in range(0,len(nums)):
                if nums[i]<nums[j]:
                    nums[i],nums[j]=nums[j],nums[i]
        