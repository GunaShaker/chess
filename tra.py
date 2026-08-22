import tkinter as tk
from PIL import Image,ImageTk
import numpy as np

root = tk.Tk()
root.title("MY_CHESS")
root.geometry("700x700")
root.resizable(False,False)
square_size = 88
W_pawn = Image.open("W_pawn.png").resize((88,88))
W_pawn = ImageTk.PhotoImage(W_pawn)
B_pawn = Image.open("B_pawn.png").resize((88,88))
B_pawn = ImageTk.PhotoImage(B_pawn)
W_rook = Image.open("W_rook.png").resize((88,88))
W_rook = ImageTk.PhotoImage(W_rook)
W_knight = Image.open("W_knight.png").resize((88,88))
W_knight = ImageTk.PhotoImage(W_knight)
W_bishop = Image.open("W_bishop.png").resize((88,88))
W_bishop = ImageTk.PhotoImage(W_bishop)
W_queen = Image.open("W_queen.png").resize((88,88))
W_queen = ImageTk.PhotoImage(W_queen)
B_rook = Image.open("B_rook.png").resize((88,88))
B_rook = ImageTk.PhotoImage(B_rook)
B_knight = Image.open("B_knight.png").resize((88,88))
B_knight = ImageTk.PhotoImage(B_knight)
B_bishop = Image.open("B_bishop.png").resize((88,88))
B_bishop = ImageTk.PhotoImage(B_bishop)
B_queen = Image.open("B_queen.png").resize((88,88))
B_queen = ImageTk.PhotoImage(B_queen)
B_king = Image.open("B_king.png").resize((88,88))
B_king = ImageTk.PhotoImage(B_king)


white_pieces = [W_rook,W_knight,W_bishop,W_queen]
black_pieces = [B_rook,B_knight,B_bishop,B_queen]


canvas = tk.Canvas(root, width = 708,height = 708)
canvas.pack()

board = np.zeros((8,8))
for row in range(8):
    for coloumn in range(8):
        x1 = coloumn*square_size
        y1 = row*square_size
        x2 = x1+square_size
        y2 = y1+square_size
        coulour = "white" if (row+coloumn)%2 == 0 else "black"
        canvas.create_rectangle(x1,y1,x2,y2,fill = coulour)
pawn = canvas.create_image(square_size,square_size*6,image = W_pawn,anchor = "nw")
rook = canvas.create_image(square_size*4,square_size*4,image = B_rook,anchor = "nw")
bishop = canvas.create_image(square_size*3,square_size*3,image = W_bishop,anchor = "nw")
knight = canvas.create_image(square_size*2,square_size*3,image = W_knight,anchor = "nw")
queen = canvas.create_image(square_size*4,square_size*7,image = W_queen,anchor = "nw")
king = canvas.create_image(square_size*3,square_size*7,image = B_king,anchor = "nw")
board[4][4] = -5
board[6][1] = 1
board[3][3] = 4
board[3][2] = 3
board[7][4] = 8
board[7][3] = 9
def get_valid_rmoves(row,col):
    valid_moves = []
    i = 1
    while row+i < 8 and board[row+i][col] == 0:
        valid_moves.append((row+i,col))
        i += 1
    i = -1
    while row+i >= 0 and board[row+i][col] == 0:
        valid_moves.append((row+i,col))
        i -= 1
    i = 1
    while col+i < 8 and board[row][col+i] == 0:
        valid_moves.append((row,col+i))
        i += 1
    i = -1
    while col+i >= 0 and board[row][col+i] == 0:
        valid_moves.append((row,col+i))
        i -= 1
    return valid_moves
    
    
def get_valid_bmoves(row,col):
    valid_moves = []
    i = row
    j = col
    while i < 7 and j < 7 and board[i+1][j+1] == 0:
        valid_moves.append((i+1,j+1))
        i += 1
        j += 1
    i = row
    j = col
    while i > 0 and j > 0 and board[i-1][j-1] == 0:
        valid_moves.append((i-1,j-1))
        i -= 1
        j -= 1
    i = row
    j = col
    while i > 0 and j < 7 and board[i-1][j+1] == 0:
        valid_moves.append((i-1,j+1))
        i -= 1
        j += 1
    i = row
    j = col
    while i < 7 and j > 0 and board[i+1][j-1] == 0:
        valid_moves.append((i+1,j-1))
        i += 1
        j -= 1
    return valid_moves


def get_valid_kmoves(row,col):
    valid_moves = []
    valid_moves.append((row+2,col+1))
    valid_moves.append((row+2,col-1))
    valid_moves.append((row-2,col+1))
    valid_moves.append((row-2,col-1))
    valid_moves.append((row+1,col+2))
    valid_moves.append((row+1,col-2))
    valid_moves.append((row-1,col+2))
    valid_moves.append((row-1,col-2))
    return valid_moves


def get_valid_qmoves(row,col):
    valid_moves = []
    i = 1
    while row+i < 8 and board[row+i][col] == 0:
        valid_moves.append((row+i,col))
        i += 1
    i = -1
    while row+i >= 0 and board[row+i][col] == 0:
        valid_moves.append((row+i,col))
        i -= 1
    i = 1
    while col+i < 8 and board[row][col+i] == 0:
        valid_moves.append((row,col+i))
        i += 1
    i = -1
    while col+i >= 0 and board[row][col+i] == 0:
        valid_moves.append((row,col+i))
        i -= 1
    i = row
    j = col
    while i < 7 and j < 7 and board[i+1][j+1] == 0:
        valid_moves.append((i+1,j+1))
        i += 1
        j += 1
    i = row
    j = col
    while i > 0 and j > 0 and board[i-1][j-1] == 0:
        valid_moves.append((i-1,j-1))
        i -= 1
        j -= 1
    i = row
    j = col
    while i > 0 and j < 7 and board[i-1][j+1] == 0:
        valid_moves.append((i-1,j+1))
        i -= 1
        j += 1
    i = row
    j = col
    while i < 7 and j > 0 and board[i+1][j-1] == 0:
        valid_moves.append((i+1,j-1))
        i += 1
        j -= 1
    return valid_moves


def get_valid_kimoves(row,col):
    valid_kimoves = []
    if (row+1,col+1) not in valid_bishop_moves and (row+1,col+1) not in valid_moves and  (row+1,col+1) not in valid_knight_moves and (row+1,col+1) not in valid_queen_moves and (row+1,col+1) not in valid_pawn_moves:
        valid_kimoves.append((row+1,col+1))
    if (row-1,col-1) not in valid_bishop_moves and (row-1,col-1) not in valid_moves and  (row-1,col-1) not in valid_knight_moves and (row-1,col-1) not in valid_queen_moves and (row-1,col-1) not in valid_pawn_moves:
        valid_kimoves.append((row-1,col-1))
    if (row+1,col-1) not in valid_bishop_moves and (row+1,col-1) not in valid_moves and  (row+1,col-1) not in valid_knight_moves and (row+1,col-1) not in valid_queen_moves and (row+1,col-1) not in valid_pawn_moves:
        valid_kimoves.append((row+1,col-1))
    if (row-1,col+1) not in valid_bishop_moves and (row-1,col+1) not in valid_moves and  (row-1,col+1) not in valid_knight_moves and (row-1,col+1) not in valid_queen_moves and (row-1,col+1) not in valid_pawn_moves:
        valid_kimoves.append((row-1,col+1))
    if (row+1,col) not in valid_bishop_moves and (row+1,col) not in valid_moves and  (row+1,col) not in valid_knight_moves and (row+1,col) not in valid_queen_moves and (row+1,col) not in valid_pawn_moves:
        valid_kimoves.append((row+1,col))
    if (row,col+1) not in valid_bishop_moves and (row,col+1) not in valid_moves and  (row,col+1) not in valid_knight_moves and (row,col+1) not in valid_queen_moves and (row,col+1) not in valid_pawn_moves:
        valid_kimoves.append((row,col+1))
    if (row,col-1) not in valid_bishop_moves and (row,col-1) not in valid_moves and  (row,col-1) not in valid_knight_moves and (row,col-1) not in valid_queen_moves and (row,col-1) not in valid_pawn_moves:
        valid_kimoves.append((row,col-1))
    if (row-1,col) not in valid_bishop_moves and (row-1,col) not in valid_moves and  (row-1,col) not in valid_knight_moves and (row-1,col) not in valid_queen_moves and (row-1,col) not in valid_pawn_moves:
        valid_kimoves.append((row-1,col))
    return valid_kimoves

def can_capture(present_row,present_col,row,col): #needs an update when check system is added
    if board[present_row][present_col]*board[row][col] < 0:
        if abs(board[row][col]) != 9:
            return True
    return False
valid_pawn_moves = [(5,1),(4,1)]
valid_moves = get_valid_rmoves(4,4)
valid_bishop_moves = get_valid_bmoves(3,3)
valid_knight_moves = get_valid_kmoves(3,2)
valid_queen_moves = get_valid_qmoves(7,4)
valid_king_moves = get_valid_kimoves(7,3)
print(board)
print(valid_king_moves)
selected = 0
def click(event):
    global selected,valid_moves,valid_pawn_moves,valid_bishop_moves,valid_knight_moves,valid_queen_moves,valid_king_moves
    col = event.x//square_size
    row = event.y//square_size
    if selected == 0:
        if board[row][col] != 0:
            selected = board[row][col]
    elif selected == 1:
        selected = 0
        x,y = canvas.coords(pawn)
        present_row = int(y//square_size)
        present_col = int(x//square_size)
        if  (row,col) in valid_pawn_moves:
            print(f"before moving : {valid_pawn_moves}")
            if board[row][col] == 0 or can_capture(present_row,present_col,row,col):
                if can_capture(present_row,present_col,row,col):
                    if board[row][col] == -5:
                        canvas.delete(rook)
                    if board[row][col] == 3:
                        canvas.delete(knight)
                    if board[row][col] == 4:
                        canvas.delete(bishop)
                    if board[row][col] == 1:
                        canvas.delete(pawn)
                    if board[row][col] == 8:
                        canvas.delete(queen)
                canvas.move(pawn,((col-present_col))*square_size,((row - present_row))*square_size)
                board[row][col] = 1
                valid_pawn_moves.clear()
                valid_pawn_moves.append((row-1,col))
                if row != present_row or col != present_col:
                    board[present_row][present_col] = 0 #after moving present row/col becomes the
                print(f"after moving : {valid_pawn_moves}")
    elif selected == -5:
        selected = 0
        x,y = canvas.coords(rook)
        present_col = int(x//square_size)
        present_row = int(y//square_size)
        valid_moves = get_valid_rmoves(present_row,present_col)
        if board[row][col] == 0 and (row,col) in valid_moves:
            canvas.move(rook,((col - present_col))*square_size,((row-present_row))*square_size)
            board[row][col] = -5
            valid_moves.clear()
            valid_moves = get_valid_rmoves(row,col)
            if (row,col) != (present_row,present_col):
                board[present_row][present_col] = 0
        print(valid_moves)
    elif selected == 4:
        selected = 0
        x,y = canvas.coords(bishop)
        present_col = int(x//square_size)
        present_row = int(y//square_size)
        valid_bishop_moves = get_valid_bmoves(present_row,present_col)
        if board[row][col] == 0 and (row,col) in valid_bishop_moves:
            canvas.move(bishop,((col - present_col))*square_size,((row-present_row))*square_size)
            board[row][col] = 4
            valid_bishop_moves.clear()
            valid_bishop_moves  = get_valid_bmoves(row,col)
            if (row,col) != (present_row,present_col):
                board[present_row][present_col] = 0
            print(valid_bishop_moves)
    elif selected == 3:
        selected = 0
        x,y = canvas.coords(knight)
        present_col = int(x//square_size)
        present_row = int(y//square_size)
        if board[row][col] == 0 and (row,col) in valid_knight_moves:
            canvas.move(knight,((col - present_col))*square_size,((row-present_row))*square_size)
            board[row][col] = 3
            valid_knight_moves.clear()
            valid_knight_moves = get_valid_kmoves(row,col)
            if (row,col) != (present_row,present_col):
                board[present_row][present_col] = 0
            print(valid_knight_moves)
    elif selected == 8:
        selected = 0
        x,y = canvas.coords(queen)
        present_col = int(x//square_size)
        present_row = int(y//square_size)
        valid_queen_moves = get_valid_qmoves(present_row,present_col)
        if board[row][col] == 0 and (row,col) in valid_queen_moves:
            canvas.move(queen,(col - present_col)*square_size,(row - present_row)*square_size)
            board[row][col] = 8
            valid_queen_moves.clear()
            valid_queen_moves = get_valid_qmoves(row,col)
            if (row,col) != (present_row,present_col):
                board[present_row][present_col] = 0
            print(valid_queen_moves)
    elif selected == 9:
        selected = 0
        x,y = canvas.coords(king)
        present_col = int(x//square_size)
        present_row = int(y//square_size)
        valid_king_moves = get_valid_kimoves(present_row,present_col)
        if  board[row][col] == 0 and (row,col) in valid_king_moves:
            canvas.move(king,(col-present_col)*square_size,(row-present_row)*square_size)
            board[row][col] = 9
            valid_king_moves.clear()
            valid_king_moves = get_valid_kimoves(row,col)
            if (row,col) != (present_row,present_col):
                board[present_row][present_col] = 0
            print(valid_king_moves)
    print(selected)
    print((row,col))
canvas.bind("<Button-1>",click)

root.mainloop()
