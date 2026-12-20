class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # brute force normal 
        if nums == []:
            return 0

        
        result = 1
        
        for i in range(len(nums)):
            current = nums[i]
            count = 1
            while current + 1 in nums:
                current +=1
                count += 1

            result = max(result,count)

        return result            
            
            
