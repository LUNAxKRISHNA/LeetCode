class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        count=0
        s1=s.rstrip()
        if (len(s1))==1:
            return 1
        for i in range(len(s1)-1,-1,-1):
            if s1[i].isalpha():
                count+=1
            else:
                return (count)
        return(count)
