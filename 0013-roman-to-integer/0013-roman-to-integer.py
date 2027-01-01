class Solution:
    def romanToInt(self, s: str) -> int:
        count = 0
        for i in range(len(s)):
            if s[i] == 'I':
                if (i+1 < len(s) and (s[i+1] == 'V' or s[i+1] == 'X')):
                    count -= 1
                else:
                    count += 1
            elif s[i] == "V":
                count += 5
            elif s[i] == "X":
                if (i+1 < len(s) and (s[i+1] == "L" or s[i+1] == "C")):
                    count -= 10
                else:
                    count += 10
            elif s[i] == "L":
                count += 50
            elif s[i] == "C":
                if (i+1 < len(s) and (s[i+1] == "D" or s[i+1] == "M")):
                    count -= 100
                else:
                    count += 100
            elif s[i] == "D":
                count += 500
            elif s[i] == "M":
                count += 1000
        return count