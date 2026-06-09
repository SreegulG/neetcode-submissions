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
            s += 1
            if f < n:
                nums[s] = nums[f]

        print(nums)
        return s