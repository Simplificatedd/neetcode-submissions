class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        slist = s.split(" ")
        encountered = set()
        if len(slist) != len(pattern):
            return False
        dictionary = dict()
        for i in range(len(pattern)):
            if pattern[i] in dictionary:
                if dictionary[pattern[i]] != slist[i]:
                    return False
            else:
                if slist[i] in encountered:
                    return False
                encountered.add(slist[i])
                dictionary[pattern[i]] = slist[i]
        return True