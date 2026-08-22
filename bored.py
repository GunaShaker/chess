import tkinter as tk
from PIL import Image,ImageTk
import numpy as np

root = tk.Tk()
root.title("MY_CHESS")
root.geometry("708x708")
root.resizable(False,False)
square_size = 88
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


def load_image(image):
    pic = Image.open(image+".png").resize((88,88))
    return ImageTk.PhotoImage(pic)
w_pawn1 = load_image("W_pawn")
w_pawn2 = load_image("W_pawn")
w_pawn3 = load_image("W_pawn")
w_pawn4 = load_image("W_pawn")
w_pawn5 = load_image("W_pawn")
w_pawn6 = load_image("W_pawn")
w_pawn7 = load_image("W_pawn")
w_pawn8 = load_image("W_pawn")
b_pawn1 = load_image("B_pawn")
b_pawn2 = load_image("B_pawn")
b_pawn3 = load_image("B_pawn")
b_pawn4 = load_image("B_pawn")
b_pawn5 = load_image("B_pawn")
b_pawn6 = load_image("B_pawn")
b_pawn7 = load_image("B_pawn")
b_pawn8 = load_image("B_pawn")
w_rook1 = load_image("W_rook")
w_knight1 = load_image("W_kinght")
w_bishop1 = load_image("W_bishop")
w_queen = load_image("W_queen")
w_rook2 = load_image("W_rook")
w_knight2 = load_image("W_kinght")
w_bishop2 = load_image("W_bishop")
b_rook1 = load_image("B_rook")
b_knight1 = load_image("B_kinght")
b_bishop1 = load_image("B_bishop")
b_rook2 = load_image("B_rook")
b_knight2 = load_image("B_kinght")
b_bishop2 = load_image("B_bishop")
b_queen = load_image("B_queen")

w_pieces = [
            [w_rook1,w_knight1,w_bishop1,w_queen,w_bishop2,w_knight2,w_rook2],
            [w_pawn1,w_pawn2,w_pawn3,w_pawn4,w_pawn5,w_pawn6,w_pawn7,w_pawn8]
            ]

w_pos = [
        [(0,7),(0,6),(0,5),(0,4),(0,2),(0,1),(0,0)],
         
         [(1,7),(1,6),(1,5),(1,4),(1,3),(1,2),(1,1),(1,0)]
         ]

b_pieces = [
            [b_rook1,b_knight1,b_bishop1,b_queen,b_bishop2,b_knight2,b_rook2],
            [b_pawn1,b_pawn2,b_pawn3,b_pawn4,b_pawn5,b_pawn6,b_pawn7,b_pawn8]
            ]

b_pos = [[(7,7),(7,6),(7,5),(7,4),(7,2),(7,1),(7,0)],
         [(6,7),(6,6),(6,5),(6,4),(6,3),(6,2),(6,1),(6,0)]]


piece_values = [[4,2,3,5,3,2,4],
                [1,1,1,1,1,1,1,1]]


print(board)
def setup():
    for i in range(len(w_pieces)):
        for j in range(len(w_pieces[i])):
            canvas.create_image(square_size*b_pos[i][j][1], square_size*b_pos[i][j][0], image=b_pieces[i][j], anchor="nw")
            board[b_pos[i][j][0]][b_pos[i][j][1]] = -piece_values[i][j]
            canvas.create_image(square_size*w_pos[i][j][1], square_size*w_pos[i][j][0], image=w_pieces[i][j], anchor="nw")
            board[w_pos[i][j][0]][w_pos[i][j][1]] = piece_values[i][j]
setup()
def click(event):
    i = event.x//square_size
    j = event.y//square_size
    if board[j][i] > 0:
        print("its white")
    elif board[j][i] < 0:
        print("its black")
    else:
        print("it empty for now")

root.bind("<Button-1>",click)

print(board)
root.mainloop()
