class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        pos = {}
        lft = 0
        best = 0

        for rgt, char in enumerate(s):
            if char in pos and pos[char] >= lft:
                lft = pos[char] + 1
            pos[char] = rgt

            best = max(best, rgt - lft + 1)
        
        return best
        