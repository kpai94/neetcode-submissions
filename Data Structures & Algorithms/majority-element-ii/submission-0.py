class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        
        temp = {}
        res = []

        for a in nums:
            if a in temp:
                temp[a] += 1
            else:
                temp[a] = 1

        for key, value in temp.items():
            if value > (len(nums)/3):
                res.append(key)

        return res

        