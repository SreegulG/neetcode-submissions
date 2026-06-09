class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums)<= 1:
            return nums
        mid = len(nums)//2
        arr1 = self.sortArray(nums[:mid])
        arr2 = self.sortArray(nums[mid:])
        return self.merge(arr1,arr2)


    def merge(self,arr1,arr2):
        i,j = 0, 0
        arr3 =[]

        while i < len(arr1) and j < len(arr2):
            if arr1[i] < arr2[j]:
                arr3.append(arr1[i])
                i += 1
            else:
                arr3.append(arr2[j])
                j += 1
        if i < len(arr1):
            arr3.extend(arr1[i:])
        
        if j < len(arr2):
            arr3.extend(arr2[j:])
        
        return arr3
