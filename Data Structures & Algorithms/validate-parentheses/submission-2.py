class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {
            '}': '{',
            ']': '[',
            ')': '('
        }
        stk = []
        for char in s:
            if char in brackets:
                if len(stk) > 0 and stk.pop() == brackets[char]:
                    continue
                else:
                    return False
            stk.append(char)
        return len(stk) == 0