class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # complement and hashmap : two pass
        indices = {}

        for i in range(len(nums)):
            indices[nums[i]] = i

        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in indices and indices[complement] != i:
                return [i,indices[complement]]

        return []