class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        strings = s.split(" ")
        if len(pattern) != len(strings):
            return False
        pattern_map, strings_map = dict(), dict()
        for i in range(len(pattern)):
            if pattern[i] in pattern_map and pattern_map[pattern[i]] != strings[i]:
                return False
            else:
                pattern_map[pattern[i]] = strings[i]
            if strings[i] in strings_map and strings_map[strings[i]] != pattern[i]:
                return False
            else:
                strings_map[strings[i]] = pattern[i]

        return True