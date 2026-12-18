class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        num=sorted(nums)
        i=0;j=len(num)-1
        while i<j:
            if num[i]+num[j]>target:
                j-=1
            elif  num[i]+num[j]<target:   
                i+=1
            else:
                num1=num[i]
                num2=num[j]
                break
        l=[]         
        for k in range(len(nums)):
            if nums[k]==num1:
                l.append(k)
            elif nums[k]==num2:
                l.append(k)
        return l        