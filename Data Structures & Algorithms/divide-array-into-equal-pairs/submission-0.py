class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        init = set()
        for num in nums:
            if num in init:
                init.remove(num)
            else:
                init.add(num)
        if init:
            return False
        return True