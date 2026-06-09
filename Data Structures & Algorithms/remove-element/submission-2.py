class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        l = 0
        cnt = 0
        r = len(nums) - 1
        while l <= r:
            if nums[l] == val:
                cnt += 1
                nums[l] = nums[r]
                r -= 1
            else:
                l += 1
        print(nums)
        return len(nums)-cnt