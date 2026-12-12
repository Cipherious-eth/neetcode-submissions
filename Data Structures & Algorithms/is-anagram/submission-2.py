class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        #this is how to implement a hashmap in python 
        #i tried using a hashset to solve it but some of the edge cases failed in that case as i didnt consider that the same element in the anagram(letter) can be repeated more than twice and that is the issue
        countS, countT = {}, {}
        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i],0)
            countT[t[i]] = 1 + countT.get(t[i],0)
        for c in countS:
            if countS[c] != countT.get(c,0): 
                return False
        return True
        
        


         