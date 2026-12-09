class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        d = dict()
        for i in range(len(arr2)):
            d[arr2[i]] = i
        return sorted(arr1 , key = lambda x : (d[x],0) if x in d else (len(arr2), x))