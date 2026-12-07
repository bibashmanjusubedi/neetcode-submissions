class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums == []:
            return 0
        # sort
        nums.sort()
        result = 1
        count = 1
        for i in range(len(nums)-1):
            if nums[i]+1 == nums[i+1]:
                count +=1
                result = max(result,count)
            elif nums[i + 1] == nums[i]:
                continue  # ignore duplicate without breaking or extending run
            else:
                count = 1
                result = max(result,count)
        return result

