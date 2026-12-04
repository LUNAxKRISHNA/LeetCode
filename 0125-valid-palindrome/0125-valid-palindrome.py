class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        newS=''
        for ch in s:
            if ch.isalnum():
                newS+=ch
        return(newS==newS[::-1])