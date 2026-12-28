class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        substring = set()
        max_len = 0
        l, r = 0, 0

        while r < len(s):

            if s[r] in substring:

                while s[r] in substring:
                    substring.remove(s[l])
                    l += 1
            substring.add(s[r])
            r += 1
            max_len = max(max_len, len(substring))

        return max_len
