class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for a in range(9):
            seen = set()
            for i in range(9):
                if board[a][i] == '.':
                    continue
                if board[a][i] in seen:
                    return False
                seen.add(board[a][i])

        for a in range(9):
            seen = set()
            for i in range(9):
                if board[i][a] == '.':
                    continue
                if board[i][a] in seen:
                    return False
                seen.add(board[i][a])
        

        for square in range(9):
            seen = set()
            for i in range(3):
                for j in range(3):
                    row = (square // 3) * 3 + i
                    col = (square % 3) * 3 + j
                    if board[row][col] == '.':
                        continue
                    if board[row][col] in seen:
                        return False
                    seen.add(board[row][col])
        return True
        

        