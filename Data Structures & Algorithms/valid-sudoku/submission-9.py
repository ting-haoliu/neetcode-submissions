class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Hash Set
        # T: O(1)
        # S: O(1)
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                value = board[r][c]

                if value == ".":
                    continue

                square_idx = (r // 3, c // 3)
                if (
                    value in rows[r] or
                    value in cols[c] or
                    value in squares[square_idx]
                ):
                    return False
                
                rows[r].add(value)
                cols[c].add(value)
                squares[square_idx].add(value)
        return True
