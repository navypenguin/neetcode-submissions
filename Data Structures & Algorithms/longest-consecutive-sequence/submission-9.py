class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        newList = [[] for i in range(len(nums))]
        print(newList)
        count = 0
        nums.sort()
        unique_list = list(dict.fromkeys(nums))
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

