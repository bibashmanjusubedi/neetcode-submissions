class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # prefix and suffix with seperate arrays for prefix, suffix and result
        prefix = 1
        suffix = 1
        prefixArray = [1]* len(nums)
        suffixArray = [1] * len(nums)
        result = [1] * len(nums)
        for i in range(len(nums)):
            if i == 0:
                prefixArray[i] = prefix
            else:
                prefix = nums[i-1] * prefix
                prefixArray[i] = prefix 


        for j in range(len(nums)-1,-1,-1):
            if j == (len(nums) -1):
                suffixArray[j] = suffix
            else:
                suffix = nums[j+1] * suffix
                suffixArray[j] = suffix

        for k in range(len(nums)):
            result[k] = prefixArray[k] * suffixArray[k]

        return result