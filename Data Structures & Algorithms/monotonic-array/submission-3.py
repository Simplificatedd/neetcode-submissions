class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        increasing = nums[0] <= nums[-1]
        for i in range(1, len(nums)):
            prev = nums[i - 1]
            curr = nums[i]
            if increasing and prev > curr:
                return False
            if not increasing and prev < curr:
                return False
        return True

