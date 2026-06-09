class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        l = 0
        cnt = 0
        r = len(nums) - 1
        while l <= r:
            while l < r and nums[r] == val:
                cnt += 1
                r -= 1
            if nums[l] == val:
                cnt += 1
                while l < r and nums[r] == val:
                    cnt += 1
                    r -= 1
                nums[l] = nums[r]
                r -= 1
                l += 1
            else:
                l += 1
        print(nums)
        return len(nums)-cnt