class Solution:
    from functools import cmp_to_key
    def largestNumber(self, nums: list[int]) -> str:
        def compare(a,b):
            x=int(str(a)+str(b))
            y=int(str(b)+str(a))
            return y-x
        nums.sort(key= cmp_to_key(compare))
        res=""
        for i in nums:
            res+=str(i)
        if res[0] == "0":
            return "0"
        return (res)