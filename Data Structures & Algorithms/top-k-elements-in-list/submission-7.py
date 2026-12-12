class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # sorting myself 1st attempt
        frequency = {}
        count = defaultdict(list)
        for num in nums:
            frequency[num] = frequency.get(num,0) + 1

        for n,c in frequency.items():
            count[c].append(n)

        
        reverseCount = dict(sorted(count.items(),reverse = True))
        reverseCountValues = list(reverseCount.values())

        result = []
        j = 0
        while len(result)<k:
            result.extend(reverseCountValues[j])
            j +=1

        return result[:k]


            



