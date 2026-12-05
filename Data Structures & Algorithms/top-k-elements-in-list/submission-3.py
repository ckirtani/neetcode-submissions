class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap=dict()
        for n in nums:
            if n not in freqMap:
                freqMap[n]=1
            else:
                freqMap[n]+=1
        heap=[]
        for n in freqMap:
            heap.append((freqMap[n], n))
        heapq.heapify(heap)
        while len(heap)>k:
            heapq.heappop(heap)
        output=[]
        for (freq, n) in heap:
            output.append(n)
        return output
        