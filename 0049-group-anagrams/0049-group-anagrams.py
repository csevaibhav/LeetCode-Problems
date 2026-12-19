class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group = defaultdict(list)

        for word in strs:
            key = "".join(sorted(word))
            group[key].append(word)

        return list(group.values())

        