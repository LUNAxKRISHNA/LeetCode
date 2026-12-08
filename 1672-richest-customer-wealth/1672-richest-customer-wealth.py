class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        max=0
        for i in range(len(accounts)):
            curr=0
            for j in range(len(accounts[0])):
                curr+=accounts[i][j]
            if max<curr:
                max=curr
                curr=0
            else:
                curr=0
        return(max)
            