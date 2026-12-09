class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()
        n = len(nums)

        for i in range(n):
            if i != 0 and nums[i] == nums[i - 1]:
                continue

            l = i + 1
            r = n - 1
            target = 0 - nums[i]

            while l < r:
                aux = nums[l] + nums[r]

                if aux > target:
                    r -= 1
                    continue
                elif aux < target:
                    l += 1
                    continue
                else:
                    res.add(tuple([nums[i], nums[l], nums[r]]))
                    l += 1
                    r -= 1

        return [list(i) for i in res]