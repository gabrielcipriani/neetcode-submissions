class MinStack:

    def __init__(self):
        self.stack = []
        self.minimum = float("inf")
        self.min_hist = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val <= self.minimum: # add even if dupe to survive pop()
            self.minimum = val
            self.min_hist.append(self.minimum)

    def pop(self) -> None:
        if self.stack[-1] == self.min_hist[-1]:
            self.min_hist.pop()
            if self.min_hist:
                self.minimum = self.min_hist[-1]
            else:
                self.minimum = float("inf")
        self.stack.pop()
        
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minimum
