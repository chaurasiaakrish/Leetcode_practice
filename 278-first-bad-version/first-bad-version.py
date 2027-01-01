# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left=1
        right=n
        while left<=right:

            mid=left+(right-left)//2
            if isBadVersion(mid)==True:
                if mid!=0 and isBadVersion(mid-1)!=True:
                    return mid
                elif mid!=0 and isBadVersion(mid-1)==True:
                    right=mid-1
                elif mid==0:
                    return mid
            elif isBadVersion(mid)==False:
                if mid==n:
                    return 0
                else:    
                    left=mid+1