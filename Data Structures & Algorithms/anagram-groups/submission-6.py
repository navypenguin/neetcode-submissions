class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        overall = defaultdict(list)
        for s in strs:
            bucket = [0] * 26
            for char in s:
                bucket[(ord(char) - ord('a'))] += 1
            overall[tuple(bucket)].append(s)
        return list(overall.values())