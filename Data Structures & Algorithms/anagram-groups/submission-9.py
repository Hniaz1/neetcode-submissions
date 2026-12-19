class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = defaultdict(list) #maps char count to list of anagrams
        
        for s in strs:
            count =[0] * 26 #26 zeroes from a to z
        
            for c in s:
                count[ord(c) - ord("a")] += 1
        
            hashMap[tuple(count)].append(s)
    
        return list(hashMap.values())
     