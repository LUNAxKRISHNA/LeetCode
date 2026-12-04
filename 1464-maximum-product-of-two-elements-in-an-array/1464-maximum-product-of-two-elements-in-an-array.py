class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n=len(nums)
        if n>=2:
            nums.sort()
            a=nums[n-1]
            b=nums[n-2]
            max_prod=(a-1)*(b-1)
            return max_prod
        else:
            return 0