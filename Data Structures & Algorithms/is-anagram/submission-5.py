class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        #crreate dictss
        cs={}
        ct={}
        #create hasmaps
        for i in range(len(s)):
            cs[s[i]]=cs.get(s[i],0)+1
            ct[t[i]]=ct.get(t[i],0)+1
        #iterate thro hashmap
        for c in cs:
            if cs[c] != ct.get(c,0):
                return False
        return True
        