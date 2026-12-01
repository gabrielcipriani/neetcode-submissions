class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0

        l = 0
        r = 1
        seen = {s[l]}
        longest = 1

        while r < len(s):      
            if s[r] not in seen: # check if already exists
                seen.add(s[r])
                if len(seen) > longest: # check if new longest
                    longest = len(seen)
                r += 1
            else:
                seen.remove(s[l])
                l += 1
        return longest
            