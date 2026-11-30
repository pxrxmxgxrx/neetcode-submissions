class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        tsmap = {}

        for i, n in enumerate(nums):
            if n in tsmap:
                return [tsmap[n], i]

            tsmap[target - n] = i
        