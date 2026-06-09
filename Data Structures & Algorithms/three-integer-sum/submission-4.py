class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        ans = []
        n = len(nums)

        for i in range(n-1):
            target = -nums[i]
            l = i + 1
            r = n -1
            while l < r:
                s = nums[l]+nums[r]
                if s < target:
                    l += 1
                elif s > target:
                    r -= 1
                else:
                    cord = (nums[i],nums[l],nums[r])
                    if cord not in ans:
                        ans.append(cord)
                    l += 1
                    r -= 1
        print(ans)
        return ans