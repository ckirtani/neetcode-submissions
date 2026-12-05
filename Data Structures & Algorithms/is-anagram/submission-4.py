class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        freqCounter=[0]*26
        for ch in s:
            freqCounter[ord(ch)-ord('a')]+=1
        for ch in t:
            freqCounter[ord(ch)-ord('a')]-=1
        for i in range(26):
            if freqCounter[i]!=0:
                return False
        return True
        