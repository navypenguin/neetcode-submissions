class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        overall = []
        values = defaultdict(int)
        for val in nums:
            values[val] += 1
        for i in range(k):
            overall.append(max(values, key=values.get))
            del values[max(values, key=values.get)]

        return overall


        