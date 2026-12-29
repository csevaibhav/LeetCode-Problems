class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        base = strs[0]

        for idx, char in enumerate(base):
            for word in strs[1:]:
                if idx == len(word) or word[idx] != char:
                    return base[:idx]
        
        return base
        