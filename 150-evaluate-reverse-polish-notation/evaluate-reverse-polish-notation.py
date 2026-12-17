import math
class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        operator = None
        for i in tokens:
            if i == '+':
                operator = 0
            elif i == '-':
                operator = 1
            elif i == '*':
                operator = 2
            elif i == '/':
                operator = 3
            else:
                stack.append(int(i))
                continue
            j = stack.pop()
            k = stack.pop()
            val = 0
            match operator:
                case 0:
                    val = k + j
                case 1:
                    val = k - j
                case 2:
                    val = k * j
                case 3:
                    if k * j > 0:
                        val = k // j
                    else:
                        val = math.ceil(k / j)
            stack.append(val)
            print(val)
        return stack[0]

