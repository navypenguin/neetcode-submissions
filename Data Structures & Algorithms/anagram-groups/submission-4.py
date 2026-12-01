class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        overall = defaultdict(list)
        for s in strs:
            key = "".join(sorted(s))
            overall[key].append(s)
        return list(overall.values())