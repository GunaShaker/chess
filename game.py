from board_setup import set_up
from board import Board
from pawn import pawn # because of extra instacse variable and should also add king 
from Move_validator import valid_move
class Game():

    def __init__(self):
        self.board = Board()
        set_up(self.board)
        self.turn = "W"
        self.selected = None


    def click(self,row,col):
        if self.selected == None:
            if self.board.grid[row][col] == None:
                return
            else:
                if self.board.grid[row][col].color == self.turn:
                    self.selected = self.board.grid[row][col]
        else:
            #if a differnt piece of the colour is seleted
            if self.board.grid[row][col] and  self.board.grid[row][col].color == self.selected.color:
                self.selected = self.board.grid[row][col]
                return
            if  valid_move(self.selected,self.board,row,col):
                self.selected.row = row
                self.selected.col = col
                if isinstance(self.selected,pawn):
                    if not self.selected.moved:
                        self.selected.moved = True
                self.turn = "W" if self.selected.color == "B" else "B"
                self.selected = None


    def check_CheakMate(self):
        # jut check if a valid move if exsits return false else return true and clear the self.board to display player won 
        #the bug you get after adding this in GUI is due to the move update happening inside the valid move 
        pieces_on_board = []
        for i in range(8):
            for j in range(8):
                if self.board.grid[i][j] is not None:
                    pieces_on_board.append(self.board.grid[i][j])
        all_valid_moves= []
        for piece in pieces_on_board:
            for move in piece.valid_moves(self.board):
                r,c = move
                if valid_move(piece,self.board,r,c):
                    return True
        return False
