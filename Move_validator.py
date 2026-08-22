from king import king

def find_king(board,color):
    for i in range(8):
        for j in range(8):
            if isinstance(board.grid[i][j],king) and board.grid[i][j].color == color:
                return (i,j)

            
def in_check(board,color):
    row,col = find_king(board,color)
    pieces_on_board = []
    for i in range(8):
        for j in range(8):
            if  board.grid[i][j] != None and not isinstance(board.grid[i][j],king):
                pieces_on_board.append(board.grid[i][j])
    for piece in pieces_on_board:
        if piece.color != color and (row,col) in piece.valid_moves(board):
            return True
    return False


def valid_move(piece,board,row,col):
    curr_piece = None
    if (row,col) in piece.valid_moves(board):
        if board.grid[row][col] is not None:
            curr_piece = board.grid[row][col]
        board.grid[piece.row][piece.col] = None
        board.grid[row][col] = piece
        t_row = piece.row
        t_col = piece.col
        piece.row = row
        piece.col = col

        if in_check(board,piece.color):
            board.grid[t_row][t_col] = piece
            piece.row = t_row
            piece.col = t_col
            board.grid[row][col] = curr_piece
            print("your in check")
            return False
        if curr_piece:
            curr_piece.row = None #to make sure the piece isnt drawn on the board
        return True