class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for a in range(len(numbers)):
            for b in range(a+1, len(numbers)):
                if numbers[b]+numbers[a] ==target:
                    return [a+1,b+1]
        