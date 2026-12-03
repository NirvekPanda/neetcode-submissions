class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] # tuple: (temp, day)
        res = [0] * len(temperatures)

        for i, temp in enumerate(temperatures):

            while stack and temp > stack[-1][0]:
                tmp, idx = stack.pop()
                res[idx] = i - idx 
            
            stack.append((temp,i))

        return res