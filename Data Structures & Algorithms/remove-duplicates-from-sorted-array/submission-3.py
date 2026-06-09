class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n = len(nums)
        if n<2:
            return n

        s = 0
        for f in range(1,n):
            if nums[s]!=nums[f]:
                s += 1
                nums[s] = nums[f]

        return s+1