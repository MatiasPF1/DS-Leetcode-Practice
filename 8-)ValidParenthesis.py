def isValid(self, s):
        stack = []
        closeDicti = { ")" : "(", "]" : "[", "}" : "{" }
        for c in s:
            if c in closeDicti:
                if stack and stack[-1] == closeDicti[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False
        