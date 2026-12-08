class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # hash set
        numSet = set(nums)
        result = 0 
        for num in numSet:
            if (num - 1) not in numSet:
                length = 0
                while (num + length) in numSet:
                    length +=1
                result = max(result,length)
        return result

            
            
