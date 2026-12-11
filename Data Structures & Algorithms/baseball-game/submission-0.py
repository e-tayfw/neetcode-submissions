class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack, res = [], 0
        for val in operations:
            if val == "+":
                res += stack[-1] + stack[-2]
                stack.append(stack[-1] + stack[-2])
            elif val == "D":
                res += 2 * stack[-1]
                stack.append(2 * stack[-1])
            elif val == "C":
                rem = stack.pop()
                res -= rem
            else:
                stack.append(int(val))
                res += int(val)
            print(f"{val:>3} | stack={stack} | res={res} | actual_sum={sum(stack)}")
        return res

        