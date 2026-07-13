class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()

        def dfs(index, current_path, current_sum):
            if current_sum == target:
                res.append(list(current_path))
                return

            for i in range(index, len(nums)):
                if current_sum + nums[i] > target:
                    break

                current_path.append(nums[i])
                dfs(i, current_path, current_sum + nums[i])
                current_path.pop()

        dfs(0,[], 0)
        return res        