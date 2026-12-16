class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        dictionary = dict()
        for char in magazine:
            if char in dictionary:
                dictionary[char] += 1
            else:
                dictionary[char] = 1
        for char in ransomNote:
            if char not in dictionary:
                return False
            elif dictionary[char] <= 0:
                return False
            else:
                dictionary[char] -= 1
        return True