class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        seen = defaultdict(int)

        for i, c in enumerate(s):
            seen[c] += 1
            seen[t[i]] -= 1

        for val in seen.values():
            if val != 0:
                return False

        return True

