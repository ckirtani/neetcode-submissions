class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freqMap=dict()
        for s in strs:
            arr=[0]*26
            for c in s:
                arr[ord(c)-ord('a')]+=1
                #print(ord(c)-ord('a'))
            #print(arr)
            s_freq="-".join(str(n) for n in arr)
            #print(s_freq)
            if s_freq not in freqMap:
                freqMap[s_freq]=[s]
            else:
                freqMap[s_freq].append(s)
        #print(freqMap)
        output=[]
        for freq in freqMap:
            group=[]
            for s in freqMap[freq]:
                group.append(s)
            output.append(group)
        return output





        