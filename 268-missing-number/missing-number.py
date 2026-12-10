class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        num = set(nums)
        for i in range(len(nums) + 1):
            if i not in num:
                return i
        