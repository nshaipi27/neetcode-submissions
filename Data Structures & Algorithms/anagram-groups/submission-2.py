class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagrams = defaultdict(list)

        for s in strs:
            t = ''.join(sorted(s))
            anagrams[t].append(s)
        
        return list(anagrams.values())
