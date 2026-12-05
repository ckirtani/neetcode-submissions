class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        left_sum=dict()
        total_sum=0
        for t in nums:
            total_sum+=t
        
        l=0
        for i in range(len(nums)):
            if l not in left_sum:
                left_sum[l]=1
            else:
                left_sum[l]+=1
            l+=nums[i]
        r=0
        target=total_sum-k
        ct=0
        sm=total_sum
        for i in range(len(nums)-1, -1, -1):
            if target-r in left_sum:
                ct+=left_sum[target-r]
                
            curr_left=sm-nums[i]
            sm=sm-nums[i]
            left_sum[curr_left]=max(left_sum[curr_left]-1, 0)
            r+=nums[i]
        return ct


        
            

        