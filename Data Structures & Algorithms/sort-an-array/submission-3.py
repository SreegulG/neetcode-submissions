class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        self.merge_sort(nums,0,len(nums)-1)
        return nums

    def merge_sort(self,nums,l,r):
        if l == r:
            return 
        mid = (r+l)//2
        self.merge_sort(nums,l,mid)
        self.merge_sort(nums,mid+1,r)
        self.merge(l,r,mid,nums)
    
    
    def merge(self,l,r,mid,nums):
        arr1 = nums[l:mid+1]
        arr2 = nums[mid+1:r+1]
        i = j = 0
        k = l

        while i < len(arr1) and j < len(arr2):
            if arr1[i]<arr2[j]:
                nums[k] = arr1[i]
                i += 1
            else:
                nums[k] = arr2[j]
                j += 1
            k += 1
        
        while i < len(arr1):
            nums[k] = arr1[i]
            i += 1
            k += 1
        while j < len(arr2):
            nums[k] = arr2[j]
            j += 1
            k += 1
        

