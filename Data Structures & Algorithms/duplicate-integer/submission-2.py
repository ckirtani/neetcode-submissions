class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        tracker=set()
        for n in nums:
            tracker.add(n)
        if len(tracker)==len(nums):
            return False
        return True
        