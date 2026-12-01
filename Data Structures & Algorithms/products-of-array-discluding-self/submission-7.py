class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # using prefix and postfix
        result = [1] *len(nums)
        prefix = 1
        postfix = 1
        for i in range(len(nums)):
            if i == 0 :
                prefix = 1
            else :
                prefix *=nums[i-1]
            
            result[i] *= prefix
        
        for j in range(len(nums)-1,-1,-1):
            if j == len(nums)-1:
                postfix = 1
            else:
                postfix *= nums[j+1]
            
            result[j] *= postfix
        return result