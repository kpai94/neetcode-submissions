class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter1={}
        counter2={}

        for x in s:
            if x in counter1:
                counter1[x]+=1
            else:
                counter1[x]=1
        
        for x in t:
            if x in counter2:
                counter2[x]+=1
            else:
                counter2[x]=1

        return (counter1 == counter2)

        
        