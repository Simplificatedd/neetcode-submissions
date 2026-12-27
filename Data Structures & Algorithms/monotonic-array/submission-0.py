class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        sortednums = nums.copy()
        sortednums.sort()
        reverse = sortednums.copy()
        reverse.reverse()
        return sortednums == nums or reverse == nums