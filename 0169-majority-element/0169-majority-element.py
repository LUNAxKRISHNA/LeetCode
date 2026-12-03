class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        content={}
        for i in range (len(nums)):
            if nums[i] not in content:
                content[nums[i]]=1
            else:
                content[nums[i]]+=1
        for key,value in content.items():
            if value>(len(nums)/2):
                return key