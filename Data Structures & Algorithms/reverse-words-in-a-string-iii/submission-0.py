class Solution:
    def reverseWords(self, s: str) -> str:
        splitted = s.split(" ")
        listed = []
        for s in splitted:
            listed.append(s[::-1])
        return " ".join(listed)