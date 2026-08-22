from piece import piece


class queen(piece):
    def valid_moves(self, board):
        valid_moves = []

        i = self.row
        j = self.col
        while i < 7:
            i += 1
            if board.grid[i][j] is not None:
                if board.grid[i][j].color != self.color:
                    valid_moves.append((i,j))
                break
            else:
                valid_moves.append((i,j))


        i = self.row
        j = self.col
        while i > 0:
            i -= 1
            if board.grid[i][j] is not None:
                if board.grid[i][j].color != self.color:
                    valid_moves.append((i,j))
                break
            else:
                valid_moves.append((i,j))


        i = self.row
        j = self.col
        while j < 7:
            j += 1
            if board.grid[i][j] is not None:
                if board.grid[i][j].color != self.color:
                    valid_moves.append((i,j))
                break
            else:
                valid_moves.append((i,j))


        i = self.row
        j = self.col
        while j > 0:
            j -= 1
            if board.grid[i][j] is not None:
                if board.grid[i][j].color != self.color:
                    valid_moves.append((i,j))
                break
            else:
                valid_moves.append((i,j))

            
        i = self.row
        j = self.col
        while i < 7 and j < 7:
            i += 1
            j += 1
            if board.grid[i][j] is not None:
                if board.grid[i][j].color != self.color:
                    valid_moves.append((i,j))
                break
            else:
                valid_moves.append((i,j))


        i = self.row
        j = self.col
        while i < 7 and j > 0:
            i += 1
            j -= 1
            if board.grid[i][j] is not None:
                if board.grid[i][j].color != self.color:
                    valid_moves.append((i,j))
                break
            else:
                valid_moves.append((i,j))


        i = self.row
        j = self.col
        while i > 0 and j < 7:
            i -= 1
            j += 1
            if board.grid[i][j] is not None:
                if board.grid[i][j].color != self.color:
                    valid_moves.append((i,j))
                break
            else:
                valid_moves.append((i,j))


        i = self.row
        j = self.col
        while i > 0 and j > 0:
            i -= 1
            j -= 1
            if board.grid[i][j] is not None:
                if board.grid[i][j].color != self.color:
                    valid_moves.append((i,j))
                break
            else:
                valid_moves.append((i,j))

        return valid_moves