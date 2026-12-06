
class Solution:
    def decryptMessage(self, s: str) -> str:
        ans = ""
        stk = []
        i = 0

        while i < len(s):
            if s[i].isalpha():
                stk.append(ord(s[i]) - 97)
                i += 1

            elif s[i] == '#':
                i += 1
                p = ""

                while i < len(s) and s[i].isdigit():
                    p += s[i]
                    i += 1

                k = int(p) % 26

                for j in range(len(stk)):
                    stk[j] = (stk[j] - k) % 26
                    ans += chr(stk[j] + 97)

                stk = []

                if i < len(s):
                    ans += " "
                    i += 1

        return ans
