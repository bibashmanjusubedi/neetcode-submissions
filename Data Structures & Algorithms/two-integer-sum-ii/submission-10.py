class Solution:
    import math
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # hash map
        n = len(numbers)
        mp = defaultdict(int)
        for i in range(n):
            complement = target - numbers[i]
            if complement in mp:
                return [mp[complement],i+1]
            else:
                mp[numbers[i]] = i + 1
        return []
