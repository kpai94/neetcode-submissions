class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max=0
        for a in range(len(heights)):
            for b in range(a+1,len(heights)):
                if max < min(heights[a],heights[b])*(b-a):
                    max = min(heights[a],heights[b])*(b-a)
        return max