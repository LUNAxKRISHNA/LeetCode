class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        r=len(matrix)
        c=len(matrix[0])
        result=[]
        for i in range(c):
            row=[]
            for j in range(r):
                row.append(matrix[j][i])
            result.append(row)
        return result