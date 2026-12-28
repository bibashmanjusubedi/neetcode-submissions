class Solution:
    import math
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # binary search
        n = len(numbers)
        for i in range(n):
            temp = target - numbers[i]
            left = i + 1
            right = n - 1
            while left <= right:
                mid = (left + right) // 2
                if numbers[mid] == temp:
                    return [i + 1, mid +1]
                elif numbers[mid] < temp:
                    left = mid + 1
                elif numbers[mid] > temp:
                    right = mid - 1
            
        return []
