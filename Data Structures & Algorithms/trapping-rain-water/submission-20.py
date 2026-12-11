class Solution:
    def trap(self, height: List[int]) -> int:
        l = 1
        r = len(height) - 2
        total = 0

        lmax = height[0]
        rmax = height[len(height) - 1]

        while l <= r:
            lh = height[l]
            rh = height[r]

            lmax = max(lmax, lh)
            rmax = max(rmax, rh)

            if lmax > rmax:
                total += min(lmax, rmax) - rh
                r -= 1
            else:
                total += min(lmax, rmax) - lh
                l += 1

        return total;

    # time = O(n), space = O(1)