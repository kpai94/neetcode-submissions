class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        res = 0
        for t in tokens:
            print(f"t: {t}")
            print(f"stack: {stack}")
            if t == '+':
                res = stack.pop()+stack.pop()
                stack.append(res)
            elif t == '-':
                a,b=stack.pop(),stack.pop()
                res = b-a
                stack.append(res)
            elif t == '*':
                res = stack.pop()*stack.pop()
                stack.append(res)
            elif t == '/':
                a,b = stack.pop(),stack.pop()
                res = int(float(b)/a)
                stack.append(res)
            else:
                stack.append(int(t))
        return stack.pop()

        