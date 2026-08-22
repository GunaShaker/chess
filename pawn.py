from piece import piece


class pawn(piece):

    def __init__(self, row, col, color):
        super().__init__(row, col, color)
        self.moved = False

    def valid_moves(self, board):
        valid_moves = []

        row = self.row
        col = self.col

        direction = -1 if self.color == "W" else 1
        enemy = "B" if self.color == "W" else "W"

        # One square
        next_row = row + direction

        if 0 <= next_row < 8 and not board.grid[next_row][col]:
            valid_moves.append((next_row, col))
            
            #two steps
            if not self.moved:
                two_row = row + 2 * direction
                if 0 <= two_row < 8 and not board.grid[two_row][col]:
                    valid_moves.append((two_row, col))

        for next_col in (col - 1, col + 1):
            if 0 <= next_row < 8 and 0 <= next_col < 8:
                target = board.grid[next_row][next_col]

                if target and target.color == enemy:
                    valid_moves.append((next_row, next_col))

        return valid_moves