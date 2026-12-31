class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        count = 0
        init = defaultdict(int)
        for num in nums:
            count += init[num]
            init[num] += 1
        return count