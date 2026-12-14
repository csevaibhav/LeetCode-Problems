class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        write = 0

        for value in nums:
            if value !=0:
                if nums[write] != value:
                    nums[write] = value
                write += 1

        for i in range(write, len(nums)):
            if nums[i] != 0:
                nums[i] = 0
