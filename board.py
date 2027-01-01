"""
Conventions:
This file contains helper functions that help with board representation and extracting information from a board
Squares are consistently written as (row, col)
Row 0 = black's back rank
Row 7 = white's back rank
Pieces are written "WN" for white knight or "BR" black rook, etc.
Empty squares are an empty string: ""
Functions return None when empty squares are checked for their color or type, otherwise empty squares raise value errors
moves objects: (from_row, from_col), (to_row, to_col), promotion (none if its not a promotion)
"""

PIECE_START_SETUP = [
["R","N","B","Q","K","B","N","R"],
["P","P","P","P","P","P","P","P",],
]

HOME_ROW = {"W": 7, "B": 0}
CASTLED_COLUMNS = (1, 2, 6, 7)   # b, c, g, h files: where castling puts the king

def king_is_castled(board, color):
    """Returns True if color's king is on its home row on the b, c, g or h file,
    i.e. tucked into a corner the way castling leaves it."""
    row, col = find_king(board, color)
    return row == HOME_ROW[color] and col in CASTLED_COLUMNS

def empty_board():
    """Returns a 2D list, with indexing [row], [col] of an empty chess board"""
    return [["" for _ in range(8)] for _ in range(8)]

def starting_board():
    """Returns the standard chess starting board"""
    board = empty_board()
    black_pieces = [["B" + square for square in row] for row in PIECE_START_SETUP]
    white_pieces = [["W" + square for square in row] for row in PIECE_START_SETUP]


    board[0] = black_pieces[0] # Blacks back rank
    board[1] = black_pieces[1]
    board[6] = white_pieces[1]
    board[7] = white_pieces[0] # Whites back rank

    return board


def color_of(piece):
    """  Returns a piece's color, if an empty square, returns None
    """
    if piece == "":
        return None
    return piece[0]

def kind_of(piece):
    """  Returns a piece's type, if an empty square, returns None
    """
    if piece == "":
        return None
    return piece[1]

def opponent(color):
    """ Returns the opponent color, example, if W is inputted it returns B
    """
    if color == "W":
        return "B"
    return "W"

def on_board(row, col):
    """ Returns True if a square is on the board, returns False if not"""
    return 0 <= row <= 7 and 0 <= col <= 7

def is_empty(board):
    """Returns True if a board is empty"""
    for row in board:
        for square in row:
            if square != "":
                return False
    return True

def make_move (board, move):
    """
    Returns a new board that has the given move applied without changing old board
    Does not account for legality, and replaces any piece with its promotion if it isn't None
    """
    new_board = [row.copy() for row in board]

    from_row, from_col = move.from_square
    to_row, to_col = move.to_square

    piece = board[from_row][from_col]
    if move.promotion is not None:
        piece = color_of(piece) + move.promotion
    #movement:
    new_board[to_row][to_col] = piece
    new_board[from_row][from_col] = ""

    return new_board

def find_king(board, color):
    """
    Returns the position of the specified king color, if no king is found, it raises a ValueError
    """
    for row_index, row in enumerate(board):
        for col_index, square in enumerate(row):
            if kind_of(square) == "K" and color_of(square) == color:
                return (row_index, col_index)
    raise ValueError("No King found!")




class Move:
    def __init__(self, from_square, to_square, promotion=None,q_side_castle=False,k_side_castle=False):
        self.from_square = from_square
        self.to_square = to_square
        self.promotion = promotion
        self.q_side_castle = q_side_castle
        self.k_side_castle = k_side_castle


    def __eq__(self,other):
        if type(self) is not type(other):
            return NotImplemented
        return (
            self.from_square == other.from_square
            and self.to_square == other.to_square
            and self.promotion == other.promotion
            and self.q_side_castle == other.q_side_castle
            and self.k_side_castle == other.k_side_castle
        )

    def __str__(self):
        return f"({self.from_square}), {self.to_square}, {self.promotion},{self.q_side_castle},{self.k_side_castle})"
if __name__ == "__main__":
    board4 = starting_board()
    resulting_board = make_move(board4, Move((6,4), (4,4)))
    assert board4[6][4] == "WP"
    assert resulting_board[6][4] == ""
    assert resulting_board[4][4] == "WP"
    resulting_board = make_move(board4,Move((7,7),(0,0)))
    assert resulting_board[0][0] == "WR"
    assert find_king(board4, "W") == (7,4)
    assert find_king(board4,"B") == (0,4)
    board6 = empty_board()
    assert is_empty(board4) is False
    assert is_empty(board6) is True
    assert color_of("BR") == "B"
    assert color_of("") is None
    assert kind_of("WN") == "N"
    assert kind_of("") is None
    assert opponent("W") == "B"
    assert opponent("B") == "W"
    assert on_board(0,9) is False
    assert on_board(1,3) is True
    start = starting_board()
    assert start[7][3] == "WQ"   # white queen on d1
    assert start[0][4] == "BK"
    try:
        find_king(board6, "W")
    except ValueError:
        pass
    else:
        raise AssertionError("A value error should be raised if there is no king on the board")
    a = Move((6, 4), (4, 4))
    b = Move((6, 4), (4, 4))

    assert a == b
    assert a in [b]
    c = Move((6,4), (4,4), "Q")
    assert not c == b
    assert not c == None


    print("All tests passed!")