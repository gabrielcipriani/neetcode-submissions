class Solution:
    def minWindow(self, s: str, t: str) -> str:
        shortest_len = float("inf")
        l = 0
        best_l = 0
        best_r = 0

        count = {}
        for letter in t:
            count[letter] = count.get(letter, 0) + 1

        window = {}

        for r in range(len(s)):
            window[s[r]] = window.get(s[r], 0) + 1

            if all(window.get(letter, 0) >= count[letter] for letter in count):
                while window[s[l]] - 1 >= count.get(s[l], 0):
                    window[s[l]] -= 1
                    l += 1
                if r + 1 - l < shortest_len:
                    shortest_len = r + 1 - l
                    best_l = l
                    best_r = r

        if shortest_len < float("inf"):
            return s[best_l:best_r+1]    
        else:
            return ""