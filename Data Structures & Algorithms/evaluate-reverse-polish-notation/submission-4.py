class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        # invariant: two numbers in stack before operator
        for char in tokens:
            match char:
                case "+":
                    num2 = stack.pop()
                    num1 = stack.pop()
                    stack.append(num1 + num2)
                case "-":
                    num2 = stack.pop()
                    num1 = stack.pop()
                    stack.append(num1 - num2)
                case "*":
                    num2 = stack.pop()
                    num1 = stack.pop()
                    stack.append(num1 * num2)
                case "/":
                    num2 = stack.pop()
                    num1 = stack.pop()
                    stack.append(int(num1 / num2))
                case _:
                    stack.append(int(char))

        return stack[-1]