class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter_t={}
        counter_s={}
        for i in s:
            if i not in counter_s.keys():
                counter_s[i]=1
            else:
                counter_s[i]+=1
        for i in t:
            if i not in counter_t.keys():
                counter_t[i]=1
            else:
                counter_t[i]+=1
        if counter_t==counter_s:
            return True
        return False
        
               
