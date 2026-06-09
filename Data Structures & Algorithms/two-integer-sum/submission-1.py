class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s = {}
        
        for i in range(len(nums)):
            print(s,i,nums[i])
            req_no = target - nums[i]
            if req_no in s and s[req_no] != i:
                return  [s[req_no],i] 
            s[nums[i]] = i

        