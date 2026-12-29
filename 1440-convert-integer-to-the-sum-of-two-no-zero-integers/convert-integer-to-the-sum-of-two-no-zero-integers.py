class Solution:
    def getNoZeroIntegers(self, n: int) -> list[int]:
        count=1
        second=n-1
        while '0' in str(second) or '0' in str(count):
            second-=1
            count+=1
        return [second,count]