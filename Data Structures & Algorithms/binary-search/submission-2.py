class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return self.bSearch(0, len(nums)-1, nums, target)

    def bSearch(self, l, r, nums, target):
        if l > r:
            return -1
        m = l + (r - l)//2 

        if nums[m] == target:
            return m
        if nums[m] > target:
            return self.bSearch(l, m-1, nums, target)
        return self.bSearch(m+1, r, nums, target)