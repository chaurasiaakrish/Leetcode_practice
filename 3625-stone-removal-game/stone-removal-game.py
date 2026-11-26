class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n<10:
            return False
        elif 10<=n<19:
            return True
        elif 27<=n<34:
            return True
        elif 40<=n<45:
            return True
        elif n>=49:
            return True
        else:
            return False                    