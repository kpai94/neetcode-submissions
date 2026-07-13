class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        product = nums[0]
        for i in range(len(nums)):
            temp=nums[i]
            product = max(product,temp)
            for j in range(i+1,len(nums)):
                temp *= nums[j]
                product=max(product,temp)
        return product
            
        