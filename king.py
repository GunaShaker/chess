from piece import piece
#####################  needs work ###############################################
class king(piece):

    def __init__(self, row, col, color):
        super().__init__(row, col, color)
        self.moved = False  # FOR CASTELING IN CASE YOU FORGET BITCH

    def valid_moves(self, board):
        valid_moves = []

        steps_to_move = [(0,1),(1,0),(0,-1),(-1,0),(1,1),(1,-1),(-1,1),(-1,1)]

        for move in steps_to_move:
            i,j = move
            row = i + self.row
            col = j + self.col
            if row >= 0 and row < 8 and col >= 0 and col > 8:
                if board.grid[row][col] == None or board.grid[row][col].color != self.color:
                    valid_moves.append(row,col)
        return valid_moves