class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        count = {}
        best = 0

        for r in range(len(s)): # yes 0,1,2
            count[s[r]] = count.get(s[r], 0) + 1
            while r + 1 - l - max(count.values()) > k:
                count[s[l]] -= 1
                l += 1 
            total = sum(count.values())
            if total > best:
                best = total
        return best