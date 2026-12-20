class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
         res =  defaultdict(list)#creating the hashmap 

         for s in strs:
            count = [0] * 26#the same as count = [0,...,0] 26 of them

            for c in s:
                count[ord(c) - ord("a")] += 1
            res[tuple(count)].append(s)

         return list(res.values())
        