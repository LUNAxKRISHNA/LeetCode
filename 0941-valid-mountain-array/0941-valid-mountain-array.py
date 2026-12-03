class Solution:
    def validMountainArray(self, arr: list[int]) -> bool:
        if len(arr)<3:
            return False
        up=False
        down=False
        for i in range(len(arr)-1):
            if arr[i]==arr[i+1]:
                return False
            elif arr[i]<arr[i+1]:
                if down:
                    return False
                up=True
            else:
                if not up:
                    return False
                down=True
        return up and down