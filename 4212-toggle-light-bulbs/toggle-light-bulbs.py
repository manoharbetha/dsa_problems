class Solution:
    def toggleLightBulbs(self, b: list[int]) -> list[int]:
        d={}
        ans=[]
        for i in range(len(b)):
            if not b[i] in d:
                d[b[i]]=1
            else:
                if d[b[i]]==1:
                    d[b[i]]=0
                else:
                    d[b[i]]=1
        for i,j in d.items():
            if j==1:
                ans.append(i)
        ans.sort()
        return ans
