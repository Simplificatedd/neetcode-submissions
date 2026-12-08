class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        satisfied = 0
        index = 0
        g.sort()
        s.sort()
        while satisfied < len(g) and index < len(s):
            if s[index] >= g[satisfied]:
                satisfied += 1
            index += 1
        return satisfied