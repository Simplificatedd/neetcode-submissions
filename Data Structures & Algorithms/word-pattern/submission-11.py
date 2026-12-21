class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        strings = s.split(" ")
        if len(pattern) != len(strings):
            return False
        pattern_map, strings_map = dict(), dict()
        for i in range(len(pattern)):
            if pattern_map.get(pattern[i], strings[i]) != strings[i]:
                return False
            else:
                pattern_map[pattern[i]] = strings[i]
            if strings_map.get(strings[i], pattern[i]) != pattern[i]:
                return False
            else:
                strings_map[strings[i]] = pattern[i]

        return True