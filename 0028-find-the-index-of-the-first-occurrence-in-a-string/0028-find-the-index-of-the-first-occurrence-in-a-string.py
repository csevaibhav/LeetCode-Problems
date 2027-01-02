class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        txt, pat = haystack, needle
        size = len(pat)
        for idx in range(len(txt) - size + 1):
            if txt[idx:idx + size] == pat:
                return idx
        return -1
        