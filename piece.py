class piece:
    def __init__(self,row,col,color):
        self.row = row
        self.col = col
        self.color = color

    def __repr__(self):
        return f"{self.color} {self.__class__.__name__}"

    def valid_moves(self,board):
        pass
