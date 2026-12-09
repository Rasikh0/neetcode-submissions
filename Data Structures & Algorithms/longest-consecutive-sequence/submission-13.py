class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)          # quick "is this number here?" checks
        longest = 0

        for x in num_set:
            # Part 1: only start counting at the first number of a run
            if x - 1 not in num_set:
                # Part 2: count up while the next number exists
                current = x
                length = 1
                while current + 1 in num_set:
                    current += 1
                    length += 1

                # Part 3: keep the longest run found so far
                longest = max(longest, length)

        return longest