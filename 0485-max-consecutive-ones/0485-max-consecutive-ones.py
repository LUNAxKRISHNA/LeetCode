class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        cons = 0
        count = 0
        for elem in nums:
            if elem==1:
                count+=1
                cons=max(cons, count)
            else:
                count = 0
        return cons