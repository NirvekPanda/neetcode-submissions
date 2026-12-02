class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        if not digits:
            return []

        # tree search, store a set (any order) 

        nums = {"2": ["a","b","c"],
                "3": ["d","e","f"],
                "4": ["g","h","i"],
                "5": ["j","k","l"],
                "6": ["m","n","o"],
                "7": ["p","q","r","s"],
                "8": ["t","u","v"],
                "9": ["w","x","y","z"]
        }

        # given a digits, for each char, a branch should be made
        res = [""]
        
        for d in digits:
            curr = []

            for r in res:

                for c in nums[d]:

                    curr.append(r + c)
                    
            res = curr
        
        return res