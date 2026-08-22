import tkinter as tk
from PIL import Image, ImageTk


class GUI:
    def __init__(self, game):
        self.game = game

        self.root = tk.Tk()
        self.root.title("MY_CHESS")
        self.root.geometry("800x800")
        self.root.resizable(False, False)

        self.square_size = 100

        self.canvas = tk.Canvas(
            self.root,
            width=800,
            height=800
        )
        self.canvas.pack()

        # Keeping  references of the images dude
        self.images = {}
        self.load_images()

        # displaying the previous move
        self.last_move = None

        # Drawing initial board
        self.draw_board()

        # Right click
        self.canvas.bind("<Button-1>", self.click)

    def load_images(self):
        pieces = [
            "pawn",
            "rook",
            "knight",
            "bishop",
            "queen",
            "king"
        ]

        for color in ["W", "B"]:
            for piece in pieces:
                image = Image.open(
                    f"{color}_{piece}.png"
                ).resize(
                    (self.square_size, self.square_size)
                )

                self.images[f"{color}_{piece}"] = ImageTk.PhotoImage(image)

    def draw_board(self):
        self.canvas.delete("all")

        #if not self.game.check_CheakMate():
           # return


        for row in range(8):
            for col in range(8):

                x1 = col * self.square_size
                y1 = row * self.square_size

                x2 = x1 + self.square_size
                y2 = y1 + self.square_size

                colour = (
                    "Brown"
                    if (row + col) % 2 == 0
                    else "White"
                )

                self.canvas.create_rectangle(
                    x1,
                    y1,
                    x2,
                    y2,
                    fill=colour,
                    outline=colour
                )


        if self.last_move is not None:

            old_pos, new_pos = self.last_move

            self.highlight_square(
                old_pos[0],
                old_pos[1],
                "yellow"
            )

            self.highlight_square(
                new_pos[0],
                new_pos[1],
                "yellow"
            )

  
        for row in range(8):
            for col in range(8):

                piece = self.game.board.grid[row][col]


                #piece.row == row comes from the move validator where the row of the deleted peice is set to none ti skip its drawing
                if piece is None or piece.row == None :
                    continue

                color = piece.color

                piece_name = type(piece).__name__

                image = self.images[
                    f"{color}_{piece_name}"
                ]

                self.canvas.create_image(
                    col * self.square_size,
                    row * self.square_size,
                    image=image,
                    anchor="nw"
                )


        if self.game.selected is not None:

            piece = self.game.selected

            self.highlight_square(
                piece.row,
                piece.col,
                "blue"
            )

            valid_moves = piece.valid_moves(
                self.game.board
            )

            for row, col in valid_moves:
                self.highlight_move(row, col)

    def highlight_square(self, row, col, colour):

        x1 = col * self.square_size
        y1 = row * self.square_size

        x2 = x1 + self.square_size
        y2 = y1 + self.square_size

        self.canvas.create_rectangle(
            x1,
            y1,
            x2,
            y2,
            outline=colour,
            width=5
        )

    def highlight_move(self, row, col):

        x = col * self.square_size + self.square_size // 2
        y = row * self.square_size + self.square_size // 2

        radius = 10

        self.canvas.create_oval(
            x - radius,
            y - radius,
            x + radius,
            y + radius,
            fill="grey",
            outline="grey"
        )

    def click(self, event):

        col = event.x // self.square_size
        row = event.y // self.square_size

        # just a boundary chech which needs update after adding move stack
        if not (0 <= row < 8 and 0 <= col < 8):
            return


        selected_piece = self.game.selected

        old_position = None

        if selected_piece is not None:
            old_position = (
                selected_piece.row,
                selected_piece.col
            )


        self.game.click(row, col)



        if (
            selected_piece is not None
            and old_position is not None
        ):

            new_position = (
                selected_piece.row,
                selected_piece.col
            )

            if old_position != new_position:

                self.last_move = (
                    old_position,
                    new_position
                )


        self.draw_board()
    # the game loop will continue in the chesss.py
    def run(self):
        self.root.mainloop()