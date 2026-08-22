import tkinter as tk
from PIL import Image,ImageTk

root = tk.Tk()
root.title("MY_CHESS")
root.geometry("800x800")
root.resizable(False,False)
square_size = 100
canvas = tk.Canvas(root,width=800,height=800)
canvas.pack()

def load_image(image):
    pic = Image.open(image+".png").resize((square_size,square_size))
    return ImageTk.PhotoImage(pic)

for row in range(8):
    for coloumn in range(8):
        x1 = coloumn*square_size
        y1 = row*square_size
        x2 = x1+square_size
        y2 = y1+square_size
        coulour = "white" if (row+coloumn)%2 == 0 else "black"
        canvas.create_rectangle(x1,y1,x2,y2,fill = coulour)

w_pawn1 = load_image("w_pawn")
w_pawn2 = load_image("w_pawn")
w_pawn3 = load_image("w_pawn")
w_pawn4 = load_image("w_pawn")
w_pawn5 = load_image("w_pawn")
w_pawn6 = load_image("w_pawn")
w_pawn7 = load_image("w_pawn")
w_pawn8 = load_image("w_pawn")
b_pawn1 = load_image("b_pawn")
b_pawn2 = load_image("b_pawn")
b_pawn3 = load_image("b_pawn")
b_pawn4 = load_image("b_pawn")
b_pawn5 = load_image("b_pawn")
b_pawn6 = load_image("b_pawn")
b_pawn7 = load_image("b_pawn")
b_pawn8 = load_image("b_pawn")
w_rook1 = load_image("w_rook")
w_knight1 = load_image("w_knight")
w_bishop1 = load_image("w_bishop")
w_queen = load_image("w_queen")
w_king = load_image("w_king")
w_rook2 = load_image("w_rook")
w_knight2 = load_image("w_knight")
w_bishop2 = load_image("w_bishop")
b_rook1 = load_image("b_rook")
b_knight1 = load_image("b_knight")
b_bishop1 = load_image("b_bishop")
b_rook2 = load_image("b_rook")
b_knight2 = load_image("b_knight")
b_bishop2 = load_image("b_bishop")
b_queen = load_image("b_queen")
b_king = load_image("b_king")

w_pieces = [
            [w_rook1,w_knight1,w_bishop1,w_queen,w_king,w_bishop2,w_knight2,w_rook2],
            [w_pawn1,w_pawn2,w_pawn3,w_pawn4,w_pawn5,w_pawn6,w_pawn7,w_pawn8]
            ]

b_pos = [
        [(0,7),(0,6),(0,5),(0,4),(0,3),(0,2),(0,1),(0,0)],
         
         [(1,7),(1,6),(1,5),(1,4),(1,3),(1,2),(1,1),(1,0)]
         ]

b_pieces = [
            [b_rook1,b_knight1,b_bishop1,b_queen,b_king,b_bishop2,b_knight2,b_rook2],
            [b_pawn1,b_pawn2,b_pawn3,b_pawn4,b_pawn5,b_pawn6,b_pawn7,b_pawn8]
            ]

w_pos = [[(7,7),(7,6),(7,5),(7,4),(7,3),(7,2),(7,1),(7,0)],
         [(6,7),(6,6),(6,5),(6,4),(6,3),(6,2),(6,1),(6,0)]]






def setup():
    for i in range(len(w_pieces)):
        for j in range(len(w_pieces[i])):
            canvas.create_image(square_size*b_pos[i][j][1], square_size*b_pos[i][j][0], image=b_pieces[i][j], anchor="nw")
          
            canvas.create_image(square_size*w_pos[i][j][1], square_size*w_pos[i][j][0], image=w_pieces[i][j], anchor="nw")
            
setup() # bring the board to the intial state before starting the game

def click(event,game):
    i = event.x//square_size
    j = event.y//square_size
    game.click(j,i)


root.mainloop()

