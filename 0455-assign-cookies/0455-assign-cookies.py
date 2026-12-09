class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        count=0
        i = 0
        for cookie in s:
            if i < len(g) and cookie >= g[i]:
                i += 1
        return i
