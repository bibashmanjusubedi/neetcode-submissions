class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # brute force
        result = 0
        store = set(nums)

        for num in nums:
            streak, curr = 0, num
            while curr in store:
                streak +=1
                curr +=1
            result = max(result,streak)
        
        return result

