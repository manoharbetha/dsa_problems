class Solution:
    def minimumBuckets(self, s: str) -> int:
        s=list(s)
        ans=0
        for i,ch in enumerate(s):
            if ch=='H' and (i==0 or s[i-1]!='#'):
                if i+1<len(s) and s[i+1]=='.':
                    s[i+1]='#'
                elif i-1>=0 and s[i-1]=='.':
                    s[i-1]='#'
                else:
                    return -1
                ans+=1
        return ans