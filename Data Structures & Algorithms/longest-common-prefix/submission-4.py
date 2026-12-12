class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        for i in range(len(strs[0])):
            for strn in strs:
                if i==len(strn) or strn[i]!=strs[0][i]:
                    return strn[:i]
        return strs[0]