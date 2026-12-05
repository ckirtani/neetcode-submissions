class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count=[0]*26
        if len(s)!=len(t):
            return False
        for k in range(len(s)):
            count[ord(s[k])-ord('a')]+=1
            count[ord(t[k])-ord('a')]-=1
        for k in count:
            if k!=0:
                return False
        return True
        