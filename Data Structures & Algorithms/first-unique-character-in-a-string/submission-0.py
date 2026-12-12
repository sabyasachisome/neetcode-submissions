class Solution:
    def firstUniqChar(self, s: str) -> int:
        char_map={}
        for char in s:
            char_map[char]= 1 + char_map.get(char,0)
        for idx, char in enumerate(s):
            if char_map.get(char)==1:
                return idx
        return -1