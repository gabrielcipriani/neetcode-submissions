class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        for pos, spd in sorted(zip(position, speed), reverse = True):
            time = (target - pos) / spd # time to finish
            if not stack or time > stack[-1][1]: # no one ahead or too slow to catch up to leader
                stack.append((pos, time))
        return len(stack)
            