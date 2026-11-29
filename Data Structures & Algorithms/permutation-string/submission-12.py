from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        # define window as string? 
        l, r = 0, len(s1) # abc : 0, 3

        while l <= (n2-n1):            
            win = s2[l:l + n1] 
            # print(f'{win=}')
            
            if Counter(s1) == Counter(win):
                return True

            l += 1

        return False 