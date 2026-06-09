class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        ans = []
        n = len(nums)
        if n>0 and nums[0] > target:
            return ans
        
        for i in range(n):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            for j in range(i+1,n):
                l = j + 1
                r = n - 1
                while l < r:
                    s = nums[i] + nums[j] + nums[l] + nums[r]
                    if s < target:
                        l += 1
                    elif s > target:
                        r -= 1
                    else:
                        cord = [nums[i],nums[j],nums[l],nums[r]]
                        if cord not in ans:
                            ans.append(cord)
                        l += 1
                        r -= 1
        return ans
        