class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        area = 0

        while l < r:
            aux = min(heights[l], heights[r]) * (r - l)
            area = max(area, aux)

            if heights[l] < heights[r]:
                l += 1
                continue
            else:
                r -= 1
                continue

        return area