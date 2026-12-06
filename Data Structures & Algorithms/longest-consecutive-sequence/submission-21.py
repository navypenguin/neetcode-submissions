class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if not nums:                                  # NEW: handle empty list
            return 0

        newList = [[] for i in range(len(nums))]
        count = 0
        bucket = {}                                          # dict instead of a giant list
        for i in range(len(nums)):
            bucket[nums[i]] = bucket.get(nums[i], 0) + 1     # count each number

        test_list = []
        for key in sorted(bucket):                           # go through numbers in order
            test_list.append(key)

        unique_list = test_list
        if len(newList) > 0:
            newList[0].append(unique_list[0])

        for i in range(1, len(unique_list)):
            if len(newList[count]) == 0:
                newList[count].append(unique_list[i])
            else:
                matrix_index = len(newList[count])
                if unique_list[i] == newList[count][matrix_index - 1] + 1:
                    newList[count].append(unique_list[i])
                else:
                    count += 1
                    newList[count].append(unique_list[i])
            
        greatest_sequence = 0

        for i in range(len(newList)):
            if len(newList[i]) > greatest_sequence:
                greatest_sequence = len(newList[i])
            else:
                continue

        return greatest_sequence

