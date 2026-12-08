class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        r=len(mat)
        tot=0
        for i in range(r):
            tot+=(mat[i][i])
            if i!=r-1-i:
                tot+=(mat[i][r-1-i])
        return tot