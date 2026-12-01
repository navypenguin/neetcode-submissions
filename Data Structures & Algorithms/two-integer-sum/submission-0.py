class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = defaultdict(int)
        for i in range(len(nums)):
            value = target - nums[i]
            if value not in seen:
                seen[nums[i]] = i
            else:
                return [seen[value], i]
            