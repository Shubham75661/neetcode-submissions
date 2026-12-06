class Solution:
    def isValid(self, board: List[List[str]], x : int, y : int, c : str) -> bool:
        for l in range(0, 9):
            if board[x][l] == c:
                return False
            if board[l][y] == c:
                return False
            if board[3 * (x//3) + l // 3][3 * (y//3) + l % 3] == c:
                return False
        return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for x in range(9):
            for y in range(9):
                c = board[x][y]
                if c == ".":
                    continue
                board[x][y] = "."              # take the digit out
                ok = self.isValid(board, x, y, c)
                board[x][y] = c                # put it back
                if not ok:
                    return False
        return True
    
    