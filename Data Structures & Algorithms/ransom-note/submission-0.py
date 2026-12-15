class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        m = list(magazine)
        for char in ransomNote:
            if char in m:
                m.remove(char)
            else:
                return False
        return True