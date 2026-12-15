class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # keeping zero count and multiplying the array by all elements and dividing by that partular element except for zero once or more repetition
        product = 1
        zeroCount = 0
        for num in nums:
            if num == 0:
                zeroCount += 1
            else:
                product *=num
        

        result = [0] * len(nums)
        if zeroCount > 1:
            return result

        for i in range(len(nums)):
            if zeroCount == 1:
                if nums[i] == 0:
                    result[i] = product
                elif nums[i]!=0:
                    result[i]  = 0
                          
            else:
                result[i] = product // nums[i]
        return result

            