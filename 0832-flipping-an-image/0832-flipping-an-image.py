class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        r=len(image)
        c=len(image[0])
        for i in range(r):
            image[i].reverse()
        for i in range(r):
            for j in range(c):
                if image[i][j]==0:
                    image[i][j]=1
                else:
                    image[i][j]=0
        return image