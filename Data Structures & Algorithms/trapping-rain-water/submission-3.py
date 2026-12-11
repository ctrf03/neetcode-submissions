class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        res = 0
        leftmax = height.copy()
        rightmax = height.copy()

        for i in range(1, n):
            leftmax[i] = max(leftmax[i - 1], leftmax[i])

        for i in range(n - 2, -1, -1):
            rightmax[i] = max(rightmax[i + 1], rightmax[i])

        for i in range(n):
            water_above = min(leftmax[i], rightmax[i]) - height[i]
            res += water_above

        return res

    # time = O(n), space = O(n)