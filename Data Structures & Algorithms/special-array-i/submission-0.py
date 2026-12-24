class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        for i in range(1, len(nums)):
            current = nums[i] % 2
            previous = nums[i - 1] % 2
            if current == previous:
                return False
        return True