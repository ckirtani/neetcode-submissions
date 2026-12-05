class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count=[0]*26
        for k in s:
            count[ord(k)-ord('a')]+=1

        for k in t:
            count[ord(k)-ord('a')]-=1
        for k in count:
            if k!=0:
                return False
        return True
        