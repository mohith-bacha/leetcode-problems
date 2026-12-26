class Solution:
    @staticmethod
    def is_valid(n: int) -> int:
        rev = 0
        while n > 0:
            rem = n % 10
            rev = rev + rem**2
            n //= 10
        return rev

    def isHappy(self, n: int) -> bool:
        s = set()
        while n != 1 and n not in s:
            s.add(n)
            n = self.is_valid(n)
        
        return n == 1