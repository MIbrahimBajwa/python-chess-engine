"""
Conventions:
The file that contains the game class: a class that contains information about an ongoing game: castling rights, whose turn it is, enpassant.
"""
import movegen
from movegen import PAWN_PROMOTE_ROW
from board import starting_board, opponent, color_of, make_move, empty_board,Move, kind_of






class GameState:
    def __init__(self):
        self.board = starting_board()
        self.turn = "W"
        self.en_passant_square = None
        self.castling_rights = {
        "W": { "kingside": True, "queenside": True },
        "B": { "kingside": True, "queenside": True}
        }

    def legal_moves(self, first_only=False):
        return movegen.legal_moves(self.board, self.turn, self.castling_rights[self.turn]["queenside"],self.castling_rights[self.turn]["kingside"],first_only=first_only)

    def status(self):
        num_of_legals = len(self.legal_moves())
        if num_of_legals == 0 and movegen.in_check(self.board, self.turn):
            return "checkmate"
        if num_of_legals == 0 and not movegen.in_check(self.board,self.turn):
            return "stalemate"
        else:
            return "ongoing"
    def piece_legal_moves(self, board, row, col):
        """ returns only the move objects of a specific piece
        """
        moves = []

        piece = board[row][col]
        color = color_of(piece)

        for legals in self.legal_moves():
            if legals.from_square == (row, col):
                moves.append(legals)

        return moves



    def play_move(self, move):





        if move not in self.legal_moves():
            raise ValueError("Illegal Move!")

            # piece position
        self.apply_move(move)

    def apply_move(self, move):
        r, c = move.from_square
        piece = self.board[r][c]
        queen_side = move.q_side_castle
        king_side = move.k_side_castle


        if kind_of(piece) == "K":
            self.castling_rights[self.turn]["kingside"] = False
            self.castling_rights[self.turn]["queenside"] = False

        home_row = 7 if self.turn == "W" else 0
        if kind_of(piece) == "R":
            if (r, c) == (home_row,0):
                self.castling_rights[self.turn]["queenside"] = False
            if (r,c) == (home_row,7):
                self.castling_rights[self.turn]["kingside"] = False

        self.turn = opponent(self.turn)

        rook = opponent(self.turn) + "R"
        if queen_side:
            self.board = make_move(self.board, move)
            self.board[home_row][3] = rook
            self.board[home_row][0] = ""
        elif king_side:
            self.board = make_move(self.board, move)
            self.board[home_row][5] = rook
            self.board[home_row][7] = ""
        else:
            self.board = make_move(self.board, move)
        # test for if rook has been captured and/or isnt on starting square
        rook = self.turn + "R"
        home_row_opponent = 7 if self.turn == "W" else 0
        if self.board[home_row_opponent][0] != rook:
            self.castling_rights[self.turn]["queenside"] = False
        if self.board[home_row_opponent][7] != rook:
            self.castling_rights[self.turn]["kingside"] = False
    def __str__(self):
        return str(self.board)


    def copy(self):
        new_game = GameState()
        new_game.board = [row.copy() for row in self.board]
        new_game.turn = self.turn
        new_game.en_passant_square = self.en_passant_square
        new_game.castling_rights = {
            "W": dict(self.castling_rights["W"]),
            "B": dict(self.castling_rights["B"]),
        }
        return new_game











if __name__ == "__main__":

    game = GameState()
    assert game.status() == "ongoing"
    assert game.turn == "W"
    assert len(game.legal_moves()) == 20

    game.play_move(Move((6, 4), (4, 4)))
    assert game.turn == "B"
    game.play_move(Move((1,5),(3,5)))
    assert game.turn == "W"
    try:
        game.play_move(Move((1,6),(3,6)))
    except Exception as e:
        assert type(e) == ValueError
    game3 = GameState()
    try:
        game3.play_move(Move((6, 4), (3, 4)))
    except ValueError:
        pass
    else:
        raise AssertionError("illegal move should raise ValueError")
    game.play_move(Move((6,1),(5,1)))
    game.play_move(Move((1,6),(3,6)))
    game.play_move(Move((7,3),(3,7)))
    assert game.status() == "checkmate"
    game2 = GameState()
    test_position = empty_board()

    game4 = GameState()
    print(game4)
    game4.play_move(Move((6, 4), (4, 4)))
    game4.play_move(Move((1,4),(3,4)))
    game4.play_move(Move((7, 5), (6, 4)))
    game4.play_move(Move((1,5),(3,5)))
    game4.play_move(Move((7, 6), (5, 5)))
    game4.play_move(Move((1,6),(3,6)))
    game4.play_move(Move((7,4), (7, 6),None,False,True))
    print(game4)





    print("All tests passed!")
