class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        left = 0
        right = len(nums) - 1
        output = [0] * len(nums)
        output_index = right
        while left <= right:
            if abs(nums[left]) >= abs(nums[right]):
                output[output_index] = (nums[left] * nums[left])
                left += 1
            else:
                output[output_index] = (nums[right] * nums[right])
                right -= 1
            output_index -= 1
        return output