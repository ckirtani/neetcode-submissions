class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        leftProduct=[0]*n
        rightProduct=[0]*n

        leftProduct[0]=nums[0]
        rightProduct[n-1]=nums[n-1]

        for i in range(1, n):
            leftProduct[i]=leftProduct[i-1]*nums[i]
        for i in range(n-2, -1, -1):
            rightProduct[i]=rightProduct[i+1]*nums[i]
        
        for i in range(n):
            o=1
            if i-1>=0:
                o=leftProduct[i-1]
            if i+1<=n-1:
                o=o*rightProduct[i+1]
            nums[i]=o
        return nums


        