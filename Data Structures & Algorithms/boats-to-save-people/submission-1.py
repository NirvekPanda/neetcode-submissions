class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        
        # greedy -> min and max per boat
        res = 0
        
        l, r = 0, len(people)-1
        people.sort()

        while l <= r:
            
            if people[l] + people[r] <= limit:
                res += 1
                l += 1
                r -= 1
            elif people[r] <= limit:
                res += 1
                r -= 1
                 
        return res
