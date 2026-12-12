class MinStack:

    def __init__(self):
        self.stk = []
        self.minstk = []

    def push(self, val: int) -> None:
        self.stk.append(val)
        if not self.minstk or val <= self.minstk[-1]:
            self.minstk.append(val)
        

    def pop(self) -> None:
        if len(self.stk) <= 0:
            return null
        else:
            ele = self.stk.pop()
            if ele == self.minstk[-1]:
                self.minstk.pop()
        

    def top(self) -> int:
        if len(self.stk) <= 0:
            return null
        else:
            ele = self.stk[-1]
            return ele

        

    def getMin(self) -> int:
        return self.minstk[-1]

        
