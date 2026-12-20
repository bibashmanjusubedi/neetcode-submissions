class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # brute force with Set 
        result  = 0
        store = set(nums)

        for num in nums:
            count, current  = 0, num
            while current in store:
                count += 1
                current +=1

            result = max(result,count)

        return result
            
