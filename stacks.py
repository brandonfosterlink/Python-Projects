class Solution():
    def PosStack(self, n):
        stack = []
        q = len(n)
        for i in range(q):
            if n[i] >= 0:
                stack.append(n[i])
            else:
                continue
        return stack
    
    def PopStack(self, m):
        stack = []
        r = len(m)
        for i in range(r):
            NewStack=m.pop()
            stack.append(NewStack)
        return stack
        
s=Solution()
a = [-2, 3, 5, -1, 4, -3, 0]
b=s.PosStack(a)
print("Positive Stack:", b)

z = s.PopStack(b)
print("Popped Stack:", z)
        