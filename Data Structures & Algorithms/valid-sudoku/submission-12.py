from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)    # row number -> digits seen in that row
        cols = defaultdict(set)    # column number -> digits seen in that column
        boxes = defaultdict(set)   # (box row, box col) -> digits seen in that box

        for r in range(9):
            for c in range(9):
                val = board[r][c]

                # Part 1: skip empty cells
                if val == ".":
                    continue

                # Part 2: is this digit already in its row, column, or box?
                box = (r // 3, c // 3)
                if val in rows[r] or val in cols[c] or val in boxes[box]:
                    return False

                # Part 3: remember it in all three
                rows[r].add(val)
                cols[c].add(val)
                boxes[box].add(val)

        # Part 4: no repeats anywhere
        return True