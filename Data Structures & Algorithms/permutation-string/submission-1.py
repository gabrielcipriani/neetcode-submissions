class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        goal = {}
        for letter in s1:
            goal[letter] = goal.get(letter, 0) + 1

        l = 0
        r = 0
        count = {}
        
        while r < len(s2):
            count[s2[r]] = count.get(s2[r], 0) + 1
            if r >= len(s1) - 1: # have a window
                print("starting:", count)
                if count == goal:
                    return True
                else:
                    count[s2[l]] = count.get(s2[l], 0) - 1
                    print("after removal of count[s2[", l, "]]:", count)
                    if count[s2[l]] == 0:
                        del count[s2[l]]
                        print("after deleting:", count)
                    l += 1
            r += 1

        return False

