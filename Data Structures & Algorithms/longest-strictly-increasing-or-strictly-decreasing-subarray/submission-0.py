class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        decreasing = 1
        increasing = 1
        previous = nums[0]
        output = 1
        for num in nums:
            if num < previous:
                decreasing += 1
                increasing = 1
            elif num > previous:
                increasing += 1
                decreasing = 1
            else:
                decreasing = 1
                increasing = 1
            output = max(output, increasing, decreasing)
            previous = num
        return output