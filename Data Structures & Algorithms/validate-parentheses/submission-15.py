class Solution:
    def isValid(self, s: str) -> bool:
        h = {")":"(","}":"{","]":"["}
        stack = []

        for e in s:
            if e in h:
                if stack:
                    if stack[-1] == h[e]:
                        stack.pop()
                    else:
                        return False
                else:
                    return False
            
            else:
                stack.append(e)
        
        return len(stack) == 0