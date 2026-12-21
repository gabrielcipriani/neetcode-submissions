class MinStack:

    def __init__(self):
        self.stack = []
        self.min_hist = []

    def push(self, val: int) -> None:
        self.stack.append(val)
         # add even if dupe to survive pop() and if empty
        if not self.min_hist or val <= self.min_hist[-1]:
            self.min_hist.append(val)

    def pop(self) -> None:
        if self.stack[-1] == self.min_hist[-1]:
            self.min_hist.pop()
        self.stack.pop()
        
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_hist[-1]
