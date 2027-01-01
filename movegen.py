"""
Conventions:
This file imports from board.py, and handles legal move generation purely.
ROOK_DIRECTIONS, BISHOP_DIRECTIONS and QUEEN_DIRECTIONS are lists of tuples with the convention (row_change, col_change) that are stored in SLIDING_DIRECTION dictionary
KNIGHT_DIRECTIONS, KING_DIRECTIONS are lists of tuples with the convention (row_change, col_change) they are different from rook, bishop and queen directions because they only change the position by one iteration, not multiple. Thus they are stored in STEP_DIRECTIONS dictionary.


"""
from board import empty_board, starting_board, color_of, kind_of, opponent, on_board, make_move, find_king, Move



ROOK_DIRECTIONS = [(0,1), (1,0), (-1,0), (0,-1)]
BISHOP_DIRECTIONS = [(1,1), (-1,1), (1,-1), (-1, -1)]
KNIGHT_DIRECTIONS = [(2,1), (2,-1), (-2,1),(-2,-1), (1,2), (-1,2),(1,-2),(-1,-2)]
KING_DIRECTIONS = ROOK_DIRECTIONS + BISHOP_DIRECTIONS

SLIDING_DIRECTIONS = {
    "R": ROOK_DIRECTIONS,
    "B": BISHOP_DIRECTIONS,
    "Q": ROOK_DIRECTIONS + BISHOP_DIRECTIONS
}

STEP_DIRECTIONS = {
    "K": KING_DIRECTIONS,
    "N": KNIGHT_DIRECTIONS
}

PAWN_DIRECTIONS = {
    "W": (-1,0),
    "B": (1,0)
}

PAWN_START_ROW = {
    "W": 6,
    "B": 1

}

PAWN_PROMOTE_ROW = {
    "W": 0,
    "B": 7
}

def sliding_moves(board, row, col, directions):
    """ Returns a list of (row, col) squares the piece at (row, col)
    can move to, sliding along each direction in `directions. (Queens, Rooks and Bishops use this)
    """
    piece = board[row][col]
    piece_color = color_of(piece)
    piece_opponent = opponent(piece_color)

    available_moves = [] # empty list that will have moves appended to it

    for row_offset, col_offset in directions:
        steps =1
        while True:
            new_row = row + steps*row_offset
            new_col = col + steps* col_offset
            if on_board(new_row, new_col):
                square = board[new_row][new_col]
                square_color = color_of(square)
                if square_color == piece_opponent:
                    available_moves.append((new_row, new_col))
                    break
                elif square_color == piece_color:
                    break
                else: # empty square
                    available_moves.append((new_row, new_col))
                    steps+=1
            else: #off board
                break
    return available_moves

def step_moves(board, row, col, directions):
    """
    Returns a list of (row, col) squares the piece at (row, col) can    move to,  along each direction in directions. (Knights and Kings use this)
    """
    piece = board[row][col]
    piece_color = color_of(piece)
    available_moves = [] # empty list that will have moves appended to it
    for row_offset, col_offset in directions:
        new_row = row + row_offset
        new_col = col + col_offset
        if on_board(new_row, new_col):
            square = board[new_row][new_col]
            square_color = color_of(square)
            if square_color != piece_color :
                available_moves.append((new_row, new_col))


    return available_moves

def pawn_moves(board, row, col):
    """
    Returns a list of (row, col) squares the pawn at row, col can move to.)
    """
    piece = board[row][col]
    piece_color = color_of(piece)
    piece_opponent = opponent(piece_color)
    available_moves = [] # empty list that will have moves appended to it

    row_offset, col_offset = PAWN_DIRECTIONS[piece_color]
    one_step_row = row + row_offset
    new_col = col + col_offset
    diagonal_columns = [new_col + 1, new_col - 1]
    if on_board(one_step_row, new_col):
        square = board[one_step_row][new_col]
        square_color = color_of(square)
        if square_color is None:
            available_moves.append((one_step_row,new_col))
            if row == PAWN_START_ROW[piece_color]:
                two_step_row = row + 2*row_offset
                square = board[two_step_row][new_col]
                square_color = color_of(square)
                if square_color is None:
                    available_moves.append((two_step_row,new_col))

        for diag_col in diagonal_columns:
            if on_board(one_step_row, diag_col):
                square = board[one_step_row][diag_col]
                square_color = color_of(square)
                if square_color == piece_opponent:
                    available_moves.append((one_step_row,diag_col))

    return available_moves

def piece_moves(board, row, col):
    """
    Returns a list of (row, col) squares any given piece can move to.
    """
    piece = board[row][col]
    piece_color = color_of(piece)
    if piece_color is None:
        raise ValueError("No piece at: (" + str(row) + ", " + str(col) + ")")

    piece_type = kind_of(piece)
    if piece_type in SLIDING_DIRECTIONS:
        return sliding_moves(board,row,col, SLIDING_DIRECTIONS[piece_type])
    elif piece_type == "P":

        return pawn_moves(board, row, col)
    elif piece_type in STEP_DIRECTIONS:
        return step_moves(board, row, col, STEP_DIRECTIONS[piece_type])
    else:
        raise ValueError("Unknown piece type " + piece_type)

def pawn_attacks(board, row, col):
    """
    Returns only the diagonal attacking squares of a pawn as a list with (row, col), only disincludes squares where it's own color piece resides. useful helper for the king final legal move functoin
    """
    attack_move_list = []
    piece = board[row][col]
    piece_color = color_of(piece)
    row_offset, col_offset = PAWN_DIRECTIONS[piece_color]
    new_row = row + row_offset
    new_col = col + col_offset
    diagonal_columns = [new_col + 1, new_col - 1]
    for diag_col in diagonal_columns:
        if on_board(new_row, diag_col):
            square = board[new_row][diag_col]
            square_color = color_of(square)
            if square_color != piece_color:
                attack_move_list.append((new_row, diag_col))
    return attack_move_list



def piece_attacks(board, row, col):
    """
    Returns a list of all moves that a piece can attack (only excludes squares blocked by its own color)
    """
    piece = board[row][col]
    piece_type = kind_of(piece)
    if piece_type == "P":
        return pawn_attacks(board,row,col)
    else:
        return piece_moves(board, row, col)

def is_square_attacked(board, row, col, by_color):
    """Returns whether a square is attacked by the specified color."""

    # Preserve existing behavior for friendly-occupied squares
    if color_of(board[row][col]) == by_color:
        return False

    # Pawn attacks
    pawn_row = row - PAWN_DIRECTIONS[by_color][0]

    for pawn_col in (col - 1, col + 1):
        if on_board(pawn_row, pawn_col):
            if board[pawn_row][pawn_col] == by_color + "P":
                return True

    # Knight attacks
    for dr, dc in KNIGHT_DIRECTIONS:
        r, c = row + dr, col + dc

        if on_board(r, c):
            if board[r][c] == by_color + "N":
                return True

    # King attacks
    for dr, dc in KING_DIRECTIONS:
        r, c = row + dr, col + dc

        if on_board(r, c):
            if board[r][c] == by_color + "K":
                return True

    # Rook and queen attacks
    for dr, dc in ROOK_DIRECTIONS:
        r, c = row + dr, col + dc

        while on_board(r, c):
            piece = board[r][c]

            if piece != "":
                if piece in (by_color + "R", by_color + "Q"):
                    return True
                break

            r += dr
            c += dc

    # Bishop and queen attacks
    for dr, dc in BISHOP_DIRECTIONS:
        r, c = row + dr, col + dc

        while on_board(r, c):
            piece = board[r][c]

            if piece != "":
                if piece in (by_color + "B", by_color + "Q"):
                    return True
                break

            r += dr
            c += dc

    return False


def in_check(board, color):
    """Returns True if color king is in check, False if not
    """
    king_row, king_col = find_king(board, color)
    opponent_team = opponent(color)
    return is_square_attacked(board, king_row, king_col, opponent_team)


def promotion(board, original_move, final_move):
    """
    returns a list of move objects that have all promotions attached, this is only called when a pawn can promote
    """
    return (
    Move(original_move, final_move, "Q"),
    Move(original_move, final_move, "N"),
    Move(original_move, final_move, "B"),
    Move(original_move, final_move, "R")
    )

def can_castle(board, color):
    """
    Analyzes a position and returns whether or not a color can castle on either side. (turns as queen_side, king_side, so False, True means queen side is not possible and king_side is possible) This does not account for whether or not the king or rook has moved!
    """
    castle_ability = {
    "Q": False,
    "K": False
    }
    if in_check(board, color):
        pass
    else:
        # for queen side:
        if board[PAWN_PROMOTE_ROW[opponent(color)]][3] == "" and board[PAWN_PROMOTE_ROW[opponent(color)]][2] == "" and board[PAWN_PROMOTE_ROW[opponent(color)]][1] == "":
            if not is_square_attacked(board, PAWN_PROMOTE_ROW[opponent(color)],2, opponent(color)) and not is_square_attacked(board, PAWN_PROMOTE_ROW[opponent(color)],3,opponent(color)):
                castle_ability["Q"] = True
        # for king side:
        if board[PAWN_PROMOTE_ROW[opponent(color)]][5] == "" and board[PAWN_PROMOTE_ROW[opponent(color)]][6] == "":
            if not is_square_attacked(board, PAWN_PROMOTE_ROW[opponent(color)],5, opponent(color)) and not is_square_attacked(board, PAWN_PROMOTE_ROW[opponent(color)],6,opponent(color)):
                castle_ability["K"] = True

    return castle_ability["Q"], castle_ability["K"]


def castle(board, color, side):
    """returns the castle move object, the side is put in as "K" or "Q"
    """
    row, col = find_king(board,color)
    if side == "Q":
        return Move((row,col),(row,col-2),None, True)
    else:
        return Move((row,col),(row,col+2),None,False,True)

def legal_moves(board, color, q_side_castle=False,k_side_castle=False, first_only=False):
    """Returns a list of all moves a color can legally make as objects, accounting for pins and checks as a list of move objects: does not yet handle castling or enpassent
    """

    moves = []
    for piece_row, board_row in enumerate(board):
        for piece_col, square in enumerate(board_row):
            if color_of(square) == color:

                for potential_move in piece_moves(board,piece_row,piece_col):
                    potential_move_r, potential_move_c = potential_move
                    move = Move((piece_row, piece_col), potential_move)
                    new_board = make_move(board, move)
                    if not in_check(new_board, color):
                        if kind_of(board[piece_row][piece_col]) == "P" and potential_move_r == PAWN_PROMOTE_ROW[color]:
                            moves.extend(promotion(board, (piece_row, piece_col),potential_move))

                        else:
                            moves.append(move)
                        if first_only:
                            return moves
                if kind_of(board[piece_row][piece_col]) == "K":
                    queen_side_allowed, king_side_allowed = can_castle(board,color)
                    if q_side_castle == True and queen_side_allowed == True:
                        moves.append(castle(board,color,"Q"))
                        if first_only:
                            return moves
                    if k_side_castle == True and king_side_allowed == True:
                        moves.append(castle(board,color,"K"))
                        if first_only:
                            return moves


    return moves




## Helper function tests (get skipped when file is used as a module)



if __name__ == "__main__":
    board1 = empty_board()
    board2 = empty_board()
    board3 = empty_board()
    board3[1][3] = "BP"
    board3[2][4] = "WP"
    board3[2][2] = "BQ"
    assert not (2,2) in pawn_moves(board3, 1,3)
    assert (2,4) in pawn_moves(board3,1,3)
    board1[4][4] = "WR"
    assert len(sliding_moves(board1, 4, 4, SLIDING_DIRECTIONS["R"])) == 14
    board1[4][7] = "WK"
    board1[3][5] = "BR"
    board1[1][3] = "BP"
    board1[2][4] = "BP"

    board4 = starting_board()
    assert (5,4) in piece_moves(board4, 6,4)
    assert (4,4) in piece_moves(board4, 6,4)
    assert piece_moves(board4, 0, 0) == []
    assert len(piece_moves(board4,0,1)) == 2
    board4[5][4] = "WP"
    assert piece_moves(board4,6,4) == []
    assert (3, 3) in pawn_moves(board1, 1, 3)
    assert not (4,4) in pawn_moves(board1,2,4)
    assert (3,4) in pawn_moves(board1,2,4)
    assert not (4,7) in sliding_moves(board1, 4, 4, SLIDING_DIRECTIONS["R"])
    assert len(step_moves(board1, 4, 7, STEP_DIRECTIONS["K"])) == 5
    assert (3,4) in sliding_moves(board1, 4, 4, SLIDING_DIRECTIONS["R"])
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
    ## make_move tests
    assert (5,2) in pawn_attacks(board4, 6,1)
    assert (5,0) in pawn_attacks(board4,6,1)
    assert not (2,-1) in pawn_attacks(board4,1,0)
    board5 = starting_board()
    assert len(piece_attacks(board5, 1,0)) == 1
    board5[5][1] = "BP"
    board5[5][3] = "WP"
    assert (5,1) in piece_attacks(board5,6,2)
    assert not (5,3) in piece_attacks(board5,6,2)
    board7 = starting_board()
    assert is_square_attacked(board7,5,5,"W")
    assert is_square_attacked(board7,5,0,"W")
    assert not is_square_attacked(board7,4,4,"B")
    board8 = empty_board()
    board8[4][1] = "BR"
    board8[4][4] = "WP"
    assert is_square_attacked(board8,4,4,"B")
    assert not is_square_attacked(board8,4,5,"B")
    board = starting_board()
    assert len(legal_moves(board, "W")) == 20
    board11 = empty_board()
    board11[0][0] = "WK"
    board11[0][2] = "WN"
    board11[0][5] = "BR"

    assert len(legal_moves(board11,"W")) == 3
    board = make_move(board, Move((6, 5), (5, 5)))
    board = make_move(board, Move((1, 4), (3, 4)))
    board = make_move(board, Move((6, 6), (4, 6)))
    board = make_move(board, Move((0, 3), (4, 7)))
    assert in_check(board, "W")
    assert legal_moves(board, "W") == []
    board12 = empty_board()
    board12[1][1] = "WP"
    board12[0][2] = "BN"
    board12[1][6]= "WK"
    board12[0][4] = "BK"
    for i in legal_moves(board12,"W"):
        print(i)
    boardx = starting_board()
    boardx[0][3] = ""
    boardx[0][2] = ""
    boardx[0][1] = ""
    boardx[7][5] = ""
    boardx[7][6] = ""
    print(boardx)
    assert can_castle(boardx,"B") == (True, False)
    assert can_castle(boardx,"W") == (False, True)
    for i in legal_moves(boardx,"B", True):
        print(i)
    print("All tests passed!")


