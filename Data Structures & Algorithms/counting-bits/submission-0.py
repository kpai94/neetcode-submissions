class Solution:
    def countBits(self, n: int) -> List[int]:
        res = 0
        arr = []
        for i in range(n+1):
            while i:
                res += i%2
                i = i//2 
            arr.append(res)
            res = 0
        return arr