class Solution:
    def resultingString(self, s: str) -> str:
        stk=[]
        for i in range(len(s)):
            if not stk:
                stk.append(s[i])
            else:
                if (ord(stk[-1])-1==ord(s[i]) or ord(stk[-1])+1==ord(s[i])) or (stk[-1]=='a' and s[i]=='z') or (stk[-1]=='z' and s[i]=='a'):
                    stk.pop()
                else:
                    stk.append(s[i])
        ans=''.join(stk)
        return ans
        