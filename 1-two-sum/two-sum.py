class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # USING 2 POINTERS

        # num=sorted(nums)
        # i=0;j=len(num)-1
        # while i<j:
        #     if num[i]+num[j]>target:
        #         j-=1
        #     elif  num[i]+num[j]<target:   
        #         i+=1
        #     else:
        #         num1=num[i]
        #         num2=num[j]
        #         break
        # l=[]         
        # for k in range(len(nums)):
        #     if nums[k]==num1:
        #         l.append(k)
        #     elif nums[k]==num2:
        #         l.append(k)
        # return l        

        # USING HASHMAPS 
        freq = {}

        for i in range(len(nums)):
            var = target - nums[i]

            if var in freq:
                return [freq[var], i]

            freq[nums[i]] = i

        # return []                
