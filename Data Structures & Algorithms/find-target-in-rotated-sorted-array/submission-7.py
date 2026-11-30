class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1     # indexes of the first and last number

        while lo <= hi:
            mid = (lo + hi) // 2

            # Part 1: found it
            if nums[mid] == target:
                return mid

            # Part 2: the left half (lo..mid) is clean
            if nums[lo] <= nums[mid]:
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1      # target is inside the clean left half
                else:
                    lo = mid + 1      # target must be on the right

            # Part 3: otherwise the right half (mid..hi) is clean
            else:
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1      # target is inside the clean right half
                else:
                    hi = mid - 1      # target must be on the left

        # Part 4: nothing left to search
        return -1