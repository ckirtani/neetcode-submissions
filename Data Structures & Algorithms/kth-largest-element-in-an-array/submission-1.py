class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        kLargest = []
        n=len(nums)
        for i in range(k):
            heapq.heappush(kLargest, nums[i]) #O(log(n))
        for i in range(k,n):
            if kLargest[0]<nums[i]: # O(1)
                heapq.heappop(kLargest) # O(log(n))
                heapq.heappush(kLargest, nums[i]) # O(log(n))
        return kLargest[0]

# Evict the smallest in k+1 numbers so far.
            
        


# minheap
# 2,3 (first k)
# minheap's top=2
# 1
# Is 1>minheap's top (the smallest number till now)
# No
# no action
# 5
# Is 5>minheap's top?
# Yes
# Pop 2
# Push 5
# Top=3
# 4
# Is 4>minheap's top?
# Yes
# Pop 3
# Push 4
# Top=4
# Our heap now contains the top k largest numbers, because we evicted the smallest in k+1 numbers so far.
        