class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        start = ["(", "[" , "{"]
        end = [")", "]", "}"]
        valid_pairs = {")" : "(", "]" : "[", "}" : "{"}
        
        if len(s) == 1:
            return False

        if s[0] in end:
            return False

        for i in s:
            if stack == [] and i in end:
                return False

            if i in start:
                stack.append(i)

            if i in end:
                if valid_pairs[i] == stack[-1]:
                    stack.pop()
                else:
                    return False

        if stack:
            return False
        else:
            return True

