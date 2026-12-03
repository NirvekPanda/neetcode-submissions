class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        TEMPS = len(temperatures)

        stack = [] # tuple: (temp, day)
        res = [0] * len(temperatures)

        i = TEMPS - 1

        for i, temp in enumerate(temperatures):

            while stack and temp > stack[-1][0]:
                tmp, idx = stack.pop()
                
                res[idx] = i - idx 
            
            stack.append((temp,i))

        return res