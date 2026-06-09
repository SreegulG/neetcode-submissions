class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n = len(nums)
        if n <2:
            return n

        s = 0
        f = 1
        
        while f < n:
            while f < n and nums[s] == nums[f]:
                f += 1
            
            if f < n:
                s += 1
                nums[s] = nums[f]

        return s+1