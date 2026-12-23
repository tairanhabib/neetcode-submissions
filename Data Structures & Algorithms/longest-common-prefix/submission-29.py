class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        if "" in strs: 
            return ""

        strings = sorted(strs)

        prefix = ""

        i = 0

        while i <= min(len(strings[0]), len(strings[-1])) - 1: 
            if strings[0][i] != strings[-1][i]:
                return prefix
            else:
                prefix += strings[0][i]
                i += 1

        return prefix


 


