class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        i = 0
        j=i
        while j<len(nums):
            if nums[j]==0:
                j+=1
            else:
                nums[i],nums[j]=nums[j],nums[i]
                i+=1
                j=i    