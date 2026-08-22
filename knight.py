from piece import piece
class knight(piece):

    def valid_moves(self, board):
        valid_moves = []
        steps_to_move = [(2,1),(-2,1),(1,2),(1,-2),(-1,2),(-1,-2),(2,-1),(-2,-1)]
        row = self.row
        col = self.col

        for move in steps_to_move:
            x,y = move
            if row+x >= 0 and row+x < 8 and col+y >= 0 and col+y < 8 :
                if board.grid[row+x][col+y] == None or board.grid[row+x][col+y].color != self.color:
                    valid_moves.append((row+x,col+y))

        return valid_moves