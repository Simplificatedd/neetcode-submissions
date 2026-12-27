class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        sortednums = sorted(nums)
        reverse = sortednums[::-1]
        return sortednums == nums or reverse == nums