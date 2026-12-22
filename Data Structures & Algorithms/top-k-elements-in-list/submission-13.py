class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Part 1: count how many times each number appears
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        # Part 2: buckets[c] holds the numbers that appear exactly c times
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, c in count.items():
            buckets[c].append(num)

        # Part 3: walk from the highest count down, collecting k numbers
        result = []
        for c in range(len(nums), 0, -1):
            for num in buckets[c]:
                result.append(num)
                if len(result) == k:
                    return result

        return result