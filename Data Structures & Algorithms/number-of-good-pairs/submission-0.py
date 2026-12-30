class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        count = 0
        init = set()
        for i in range(len(nums)):
            for x in range(i+1, len(nums)):
                if nums[i] == nums[x]:
                    count += 1
        return count
