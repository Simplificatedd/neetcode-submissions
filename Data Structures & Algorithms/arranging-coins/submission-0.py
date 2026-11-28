class Solution:
    def arrangeCoins(self, n: int) -> int:
        if n <= 3:
            if n == 1:
                return n
            else:
                return n - 1

        left = 1
        right = (n // 2) + 1
        while left < right:
            mid = (left + right) // 2
            if ( (mid * (mid + 1)) // 2 ) <= n:
                left = mid + 1
            else:
                right = mid

        return left - 1