class MinStack:
    def __init__(self):
        self.items = []

    def push(self, val):
        if not self.items:
            self.items.append((val, val))
        else:
            minimum = min(val, self.items[-1][1])
            self.items.append((val, minimum))

    def pop(self):
        self.items.pop()

    def top(self):
        return self.items[-1][0]

    def getMin(self):
        return self.items[-1][1]


s = MinStack()
s.push(-2)
s.push(0)
s.push(-3)
print(s.getMin())
s.pop()
print(s.top())
print(s.getMin())
