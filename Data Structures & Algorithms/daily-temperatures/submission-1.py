class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        waiting = []

        # waiting holds only days with no answer yet
        for i in range(len(temperatures)):
            for j in reversed(waiting):
                curr_temp = temperatures[i]
                if curr_temp > temperatures[j]:
                    result[j] = i - j
                    waiting.pop()
                else:
                    break
            waiting.append(i)
        return result