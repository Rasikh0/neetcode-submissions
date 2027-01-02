class Solution:
    def findMin(self, nums: List[int]) -> int:
        low = 0
        high = len(nums) - 1

        # keep halving until only one number is left
        while low < high:
            mid = (low + high) // 2

            if nums[mid] > nums[high]:
                low = mid + 1     # mid is in the big left piece: the minimum is to the right
            else:
                high = mid        # the minimum is at mid or to its left

        return nums[low]          # low and high meet at the minimum