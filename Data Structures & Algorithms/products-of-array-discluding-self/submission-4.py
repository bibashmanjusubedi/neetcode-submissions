class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # using division operation
        product = 1
        result = [0] * len(nums)
        zero_count = 0
        for i in range(len(nums)):
            if nums[i] ==0:
                zero_count += 1
            else:
                product *=  nums[i]

        if zero_count > 1:
            return [0] * len(nums)

        for i in range(len(nums)):
            if zero_count == 1:
                if nums[i]==0:
                    result[i]= product
            else:
                result[i] = product // nums[i]

        return result
     
