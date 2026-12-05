class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        leftCounter=dict()
        for i in range(len(nums)):
            if target-nums[i] in leftCounter:
                return [leftCounter[target-nums[i]], i]
            if nums[i] not in leftCounter:
                leftCounter[nums[i]]=i
        return [-1, -1]
        