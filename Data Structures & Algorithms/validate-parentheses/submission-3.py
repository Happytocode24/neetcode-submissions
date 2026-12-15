class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for i in s:
                if stack and stack[-1]=='[' and i==']':
                    stack.pop()
                elif stack and stack[-1]=="{" and i=='}':
                    stack.pop()
                elif stack and stack[-1]=="(" and i==')':
                    stack.pop()
                else:
                    stack.append(i)
        if len(stack)>0:
                return bool(0)
        else:
                return bool(1)    