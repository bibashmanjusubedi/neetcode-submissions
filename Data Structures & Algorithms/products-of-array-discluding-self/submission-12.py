class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # brute force
        result = [1]*len(nums)

        for i in range(len(nums)):
            product = 1
            for j in range(len(nums)):
                if i == j:
                    continue #skip
                product *= nums[j]

            result[i] = product

        return result
            