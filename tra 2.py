from piece import piece
class rook(piece):
    def valid_moves(self,board):
        valid_moves = []
        row = self.row
        col = self.col


        i = 1
        while row+i < 8 :
            if board.grid[row+i][col] == None or board.grid[row+i][col].color != self.color:
                valid_moves.append((row+i,col))
            else:
                break
            i += 1


        i = -1
        while row+i >= 0 :
            if board.grid[row+i][col] == None or board.grid[row+i][col].color != self.color:
                valid_moves.append((row+i,col))
            else:
                break
            i -= 1



        i = 1
        while col+i < 8 :
            if board.grid[row][col+i] == None or board.grid[row][col+i].color != self.color:
                valid_moves.append((row,col+i))
            else:
                break
            i += 1


        i = -1
        while col+i >= 0 :
            if board.grid[row][col+i] == None or board.grid[row][col+i].color != self.color:
                valid_moves.append((row,col+i))
            else:
                break
            i -= 1

            
        return valid_moves