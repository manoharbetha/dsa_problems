class Solution:
    def secondHighest(self, s: str) -> int:
        l = []

        for i in range(len(s)):
            if s[i].isnumeric():
                l.append(int(s[i]))

        k = list(set(l))
        k.sort()

        if len(k) < 2:
            return -1
        else:
            return k[-2]