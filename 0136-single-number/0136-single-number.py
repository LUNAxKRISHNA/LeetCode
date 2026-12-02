class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        content={}
        for i in range (len(nums)):
            if nums[i] not in content:
                content[nums[i]]=1
            else:
                content[nums[i]]+=1
        print[content]
        for key,value in content.items():
            if value==1:
                return key