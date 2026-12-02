class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Hash Map of Set or List
        rows = defaultdict(list)
        columns = defaultdict(list)
        squareBoxes = defaultdict(list) # 3*3 squareBoxes

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue

                if (board[r][c] in rows[r] or board[r][c] in columns [c]or board[r][c] in squareBoxes[(r//3, c//3)]):
                    return False
                
                columns[c].append(board[r][c])
                rows[r].append(board[r][c])
                squareBoxes[(r // 3, c // 3)].append(board[r][c])

        return True

