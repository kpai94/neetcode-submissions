class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        tracker = {}

        for x, y in enumerate(nums):
            tracker[y]=x

        for x, y in enumerate(nums):
            if (target - y) in tracker:
                return [x, tracker[target-y]]
        