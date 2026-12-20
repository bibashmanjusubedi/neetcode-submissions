class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # sorting
        if nums ==[]:
            return 0
        
        nums.sort()
        result = 1
        count = 1
        for i in range(1,len(nums)):
            if nums[i] == nums[i-1]:
                continue
            if nums[i] == nums[i-1] + 1:
                count +=1
                result = max(result,count)
            else:
                count = 1
                result = max(result,count)
        return result



            
            
