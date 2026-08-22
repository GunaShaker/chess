from board import Board
from pawn import pawn
from knight import knight
from bishop import bishop
from rook import rook
from queen import queen
from king import king

def set_up(board):
    w_p1 = pawn(6,0,"W")
    board.grid[6][0] = w_p1
    w_p2 = pawn(6,1,"W")
    board.grid[6][1] = w_p2
    w_p3 = pawn(6,2,"W")
    board.grid[6][2] = w_p3
    w_p4 = pawn(6,3,"W")
    board.grid[6][3] = w_p4
    w_p5 = pawn(6,4,"W")
    board.grid[6][4] = w_p5
    w_p6 = pawn(6,5,"W")
    board.grid[6][5] = w_p6
    w_p7 = pawn(6,6,"W")
    board.grid[6][6] = w_p7
    w_p8 = pawn(6,7,"W")
    board.grid[6][7] = w_p8


    b_p1 = pawn(1,0,"B")
    board.grid[1][0] = b_p1
    b_p2 = pawn(1,1,"B")
    board.grid[1][1] = b_p2
    b_p3 = pawn(1,2,"B")
    board.grid[1][2] = b_p3
    b_p4 = pawn(1,3,"B")
    board.grid[1][3] = b_p4
    b_p5 = pawn(1,4,"B")
    board.grid[1][4] = b_p5
    b_p6 = pawn(1,5,"B")
    board.grid[1][5] = b_p6
    b_p7 = pawn(1,6,"B")
    board.grid[1][6] = b_p7
    b_p8 = pawn(1,7,"B")
    board.grid[1][7] = b_p8



    w_r1 = rook(7,0,"W")
    board.grid[7][0] = w_r1

    w_k1 = knight(7,1,"W")
    board.grid[7][1] = w_k1

    w_b1 = bishop(7,2,"W")
    board.grid[7][2] = w_b1

    w_k = queen(7,3,"W")
    board.grid[7][3] = w_k

    w_q = king(7,4,"W")
    board.grid[7][4] = w_q

    w_b2 = bishop(7,5,"W")
    board.grid[7][5] = w_b2

    w_k2 = knight(7,6,"W")
    board.grid[7][6] = w_k2

    w_r2 = rook(7,7,"W")
    board.grid[7][7] = w_r2



    b_r1 = rook(0,0,"B")
    board.grid[0][0] = b_r1

    b_k1 = knight(0,1,"B")
    board.grid[0][1] = b_k1

    b_b1 = bishop(0,2,"B")
    board.grid[0][2] = b_b1

    b_k = queen(0,3,"B")
    board.grid[0][3] = b_k

    b_q = king(0,4,"B")
    board.grid[0][4] = b_q

    b_b2 = bishop(0,5,"B")
    board.grid[0][5] = b_b2

    b_k2 = knight(0,6,"B")
    board.grid[0][6] = b_k2

    b_r2 = rook(0,7,"B")
    board.grid[0][7] = b_r2

board = Board()
set_up(board)
for i in board.grid:
    print(i)

