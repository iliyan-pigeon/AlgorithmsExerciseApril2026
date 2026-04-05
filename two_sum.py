from typing import List


# Semi brute force solution :p
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        result = []

        for i, v in enumerate(nums):
            result.append(i)

            for j in range(i+1, len(nums)):
                if v + nums[j] == target:
                    result.append(j)
                    return result

            result = []

        return result


a = Solution()
print(a.twoSum([2, 7, 11, 15], 9))