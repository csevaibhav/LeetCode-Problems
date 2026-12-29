class Solution:
    def romanToInt(self, s: str) -> int:
        vals = {'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000}
        res = 0

        for idx in range(len(s)):
            cur = vals[s[idx]]
            if idx + 1 < len(s) and cur < vals[s[idx + 1]]:
                res -= cur
            else:
                res += cur
        return res
        