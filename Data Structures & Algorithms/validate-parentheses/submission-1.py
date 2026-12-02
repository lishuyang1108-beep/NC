class Solution:
    def isValid(self, s: str) -> bool:
        self.stack = []
        for char in s:
            if char in ('(', '[', '{'):
                self.stack.append(char)
            elif char == ')':
                if self.stack == []:
                    return False
                elif self.stack[-1] == '(':
                    self.stack.pop()
                else:
                    return False
            elif char == ']':
                if self.stack == []:
                    return False
                elif self.stack[-1] == '[':
                    self.stack.pop()
                else: 
                    return False
            elif char == '}':
                if self.stack == []:
                    return False
                elif self.stack[-1] == '{':
                    self.stack.pop()
                else:
                    return False
        if self.stack == []:
            return True
        else:
            return False

        