class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        total = 0
        leftmax = [0] * n
        rightmax = [0] * n

        leftmax[0] = height[0]
        rightmax[n - 1] = height[n - 1]

        for i in range(1, len(height)):
            leftmax[i] = max(leftmax[i - 1], height[i])

        for i in range(len(height) - 2, -1, -1):
            rightmax[i] = max(rightmax[i + 1], height[i])

        for i in range(len(height)):
            l = leftmax[i]
            r = rightmax[i]
            water_above = min(l, r) - height[i]
            if water_above > 0:
                total += water_above

        return total

            
