class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        for a in range(len(nums)):
            temp = 1
            for b in range(len(nums)):
                if b == a:
                    continue
                temp *= nums[b]
            res.append(temp)
        return res
        