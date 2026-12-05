class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        ps=dict()
        ps[0]=1
        sm=0
        count=0
        for n in nums:
            sm+=n
            if sm-k in ps:
                count+=ps[sm-k]
            if sm not in ps:
                ps[sm]=1
            else:
                ps[sm]+=1
        return count


        
            

        