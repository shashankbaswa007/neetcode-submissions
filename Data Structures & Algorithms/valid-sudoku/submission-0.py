class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows, cols = len(board), len(board[0])

        def duplicate_row(l):
            seen = set()
            for num in l:
                if num == ".":
                    continue
                if num in seen:
                    return True
                seen.add(num)
            return False

        for row in range(rows):
            if duplicate_row(board[row]):
                return False

        for col in range(cols):
            if duplicate_row([board[row][col] for row in range(rows)]):
                return False

        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                box = []
                for i in range(3):
                    for j in range(3):
                        box.append(board[r+i][c+j])
                if duplicate_row(box):
                    return False

        return True