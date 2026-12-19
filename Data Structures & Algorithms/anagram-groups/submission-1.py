class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # we need to check whether we have an anagram??
        # the simplest form for checking anagrams is sorting, and then ==.
        # then, we can also maintain a list of the anagrams weve seen so far, and i

        anagrams = defaultdict(list)

        for s in strs:
            t = ''.join(sorted(s))
            anagrams[t].append(s)
        
        return list(anagrams.values())
