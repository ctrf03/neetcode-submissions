class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1

        while l < r:
            cur = numbers[l] + numbers[r]

            if cur > target:
                r -= 1
                continue
            elif cur < target:
                l += 1
                continue
            else:
                return [l + 1, r + 1]
        