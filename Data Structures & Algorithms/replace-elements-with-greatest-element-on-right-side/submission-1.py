class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        rightMax=-1
        for i in range(len(arr)-1,-1, -1):
            temp=arr[i]
            arr[i]=rightMax
            if temp>rightMax:
                rightMax=temp
        return arr
            





# [2,4,5,3,1,2]
# largest_from_right=-1
# 2->-1
# 2>-1
# largest_from_right=2
# 1->2
# 1<2
# largest_from_right=2
# 3->2
# lfr=3
# 5->3
# 5>3
# lfr=5
# 4->5
# 4<5
# lfr=5
# 2->5
# 2<5
# lfr=5

        