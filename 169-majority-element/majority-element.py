class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq={}
        maxx=float("-inf")
        for i in nums:
            freq[i]=freq.get(i,0)+1
        for i in freq:
            maxx=max(maxx,freq[i])
        for j in freq:
            if freq[j]==maxx:
                return j
