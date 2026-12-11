class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # a stack with the indices and temp needs to be tracked and will be cleared accordingly
        stack = [] # contains pair of temp and index (day)
        res = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]: # only when the next temp is higher
                stackT, stackI = stack.pop()
                res[stackI] = i - stackI
            stack.append((t, i))
        return res

        