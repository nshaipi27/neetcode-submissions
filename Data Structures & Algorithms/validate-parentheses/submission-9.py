class Solution:
    def isValid(self, s: str) -> bool:
        if s=='':
            return True
        parens =  {
            '}':'{',
            ']':'[',
            ')':'('
        } 

        stack = []
        
        for paren in s:
            if paren in parens:
                if len(stack) == 0 or stack[-1] != parens[paren]:
                    return False
                else:
                    stack.pop()
                
            else:
                stack.append(paren)
        return len(stack) == 0

# What we want to do is push to the stack
# And when we find a closing paren, we pop
# Stack is first in, last out. Our stack will be ()
# '[', '(', ']'
