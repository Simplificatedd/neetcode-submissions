class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        i, sq = 0, 0
        while sq < num:
            i += 1
            sq = i*i
            print(i, sq)
            if sq == num:
                return True
        return False