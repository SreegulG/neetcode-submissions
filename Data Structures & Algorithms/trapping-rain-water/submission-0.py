class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 
    
        l_max, r_max = 0, 0
        l, r = 0, len(height) - 1
        water = 0
        while l <= r:
            if r_max > l_max:
                trap = l_max - height[l]
                if trap>0:
                    water += trap
                l_max = max(l_max, height[l])
                l += 1
            else:
                trap = r_max - height[r]
                if trap>0:
                    water += trap
                r_max = max(r_max, height[r])
                r -= 1
        return water