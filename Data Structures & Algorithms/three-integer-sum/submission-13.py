class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()

        for i in range(len(nums)):
            if i != 0:
                if nums[i] == nums[i - 1]:
                    continue

            target = 0 - nums[i]
            l = i + 1
            r = len(nums) - 1

            while l < r:
                cur = nums[l] + nums[r]

                if cur > target:
                    r -= 1
                    continue
                elif cur < target:
                    l+= 1
                    continue
                else:
                    res.add(tuple([nums[i], nums[l], nums[r]]))
                    l += 1

    

        return list(res)