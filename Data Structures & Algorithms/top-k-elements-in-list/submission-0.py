class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap=dict()
        n=len(nums)
        freqGroup=[[] for _ in range(n)]
        
        for num in nums:
            if num not in freqMap:
                freqMap[num]=1
            else:
                freqMap[num]+=1

        for num in freqMap:
            freq=freqMap[num]
            freqGroup[freq-1].append(num)

        output=[]
        for i in range(len(freqGroup)-1, -1, -1):
            extract=min(k, len(freqGroup[i]))
            output.extend(freqGroup[i][0:extract])
            k=k-extract
            if k<=0:
                break
        return output
        