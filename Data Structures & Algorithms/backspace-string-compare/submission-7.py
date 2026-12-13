class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:

        #brute force (build s and t then compare)
        s_list = []
        t_list = []
        for char in s:
            if char == "#" and len(s_list) != 0:
                s_list.pop(len(s_list) - 1)
            elif char != "#":
                s_list.append(char)
        for char in t:
            if char == "#" and len(t_list) != 0:
                t_list.pop(len(t_list) - 1)
            elif char != "#":
                t_list.append(char)
        return s_list == t_list