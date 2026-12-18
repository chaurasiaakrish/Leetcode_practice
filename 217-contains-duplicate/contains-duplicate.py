class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        freq={}
        for i in nums:
            freq[i]=freq.get(i,0)+1
        for j in freq:
            if freq[j]>1:
                return True
        return False    

        