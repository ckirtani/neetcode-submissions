class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        tracker=dict()
        for n in nums:
            if n in tracker:
                return True
            else:
                tracker[n]=1
        return False
        