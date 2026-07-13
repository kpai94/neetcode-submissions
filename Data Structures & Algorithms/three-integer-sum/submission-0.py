class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res=set()
        nums.sort()
        for a in range(len(nums)):
            for b in range(a+1,len(nums)):
                for c in range(b+1, len(nums)):
                    if nums[a]+nums[b]+nums[c] == 0:
                        res.add(tuple([nums[a],nums[b],nums[c]]))
            
        return [list(i) for i in res]

        