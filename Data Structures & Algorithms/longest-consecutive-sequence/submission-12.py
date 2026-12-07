class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        unique_nums = set(nums)

        unique_start = set()

        for n in unique_nums:
            if n - 1 not in unique_nums:
                unique_start.add(n)

        res = 0

        for start in unique_start:
            cur = start
            lcs = 1
            while cur + 1 in unique_nums:
                cur += 1
                lcs += 1
            res = max(res, lcs)

        return res

            