from board import color_of, kind_of, starting_board, Move, king_is_castled
import movegen
import copy
import game



PIECE_VALUES = {
    "P": 100,
    "N": 320,
    "B": 330,
    "R": 500,
    "Q": 900,
    "K": 0
}

COLOR_COEFFICIENT = {
    "W": 1,
    "B": -1
}
PAWN_PST = [
    [ -0,   0,   0,   0,   0,   0,   0,   0],
    [ 50,  50,  50,  50,  50,  50,  50,  50 - 0],
    [ 10,  10,  20,  30,  30,  20,  10,  10 - 0],
    [  5,   5,  10,  25,  25,  10,   5,   5 - 0],
    [ -0,   0,   0,  35,  35,   0,   0,   0],
    [  5,  -5, -10,   0,   0, -10,  -5,   5],
    [  5,  10,  10, -20, -20,  10,  10,   5],
    [ -0,   0,   0,   0,   0,   0,   0,   0],
]

KNIGHT_PST = [
    [-50, -40, -30, -30, -30, -30, -40, -50],
    [-40, -20,   0,   0,   0,   0, -20, -40],
    [-30,   0,  10,  15,  15,  10,   0, -30],
    [-30,   5,  15,  20,  20,  15,   5, -30],
    [-30,   0,  15,  20,  20,  15,   0, -30],
    [-30,   5,  10,  15,  15,  10,   5, -30],
    [-40, -20,   0,   5,   5,   0, -20, -40],
    [-50, -40, -30, -30, -30, -30, -40, -50],
]

BISHOP_PST = [
    [-20, -10, -10, -10, -10, -10, -10, -20],
    [-10,   0,   0,   0,   0,   0,   0, -10],
    [-10,   0,   5,  10,  10,   5,   0, -10],
    [-10,   5,   5,  10,  10,   5,   5, -10],
    [-10,   0,  12,  10,  10,  12,   0, -10],
    [-10,  10,  10,  10,  10,  10,  10, -10],
    [-10,   5,   0,   0,   0,   0,   5, -10],
    [-20, -10, -10, -10, -10, -10, -10, -20],
]

ROOK_PST = [
    [ 0,   7,   7,   7,   7,   7,   7,   0],
    [ 5,  10,  10,  10,  10,  10,  10,   5],
    [-5,   0,   0,   0,   0,   0,   0,  -5],
    [-5,   0,   0,   0,   0,   0,   0,  -5],
    [-5,   0,   0,   0,   0,   0,   0,  -5],
    [-5,   0,   0,   0,   0,   0,   0,  -5],
    [-5,   0,   0,   0,   0,   0,   0,  -5],
    [ 0,   0,   0,   5,   5,   0,   0,   0],
]

QUEEN_PST = [
    [-20, -10, -10,  -5,  -5, -10, -10, -20],
    [-10,   0,   0,   0,   0,   0,   0, -10],
    [-10,   0,   5,   5,   5,   5,   0, -10],
    [ -5,   0,   5,   5,   5,   5,   0,  -5],
    [  0,   0,   5,   5,   5,   5,   0,  -5],
    [-10,   5,   5,   5,   5,   5,   0, -10],
    [-10,   0,   5,   0,   0,   0,   0, -10],
    [-20, -10, -10,  -5,  -5, -10, -10, -20],
]

KING_MG_PST = [
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-20, -30, -30, -40, -40, -30, -30, -20],
    [-10, -20, -20, -20, -20, -20, -20, -10],
    [ 20,  20,   0,   0,   0,   0,  20,  20],
    [ 20,  10,  30,   0,   0,  10,  30,  20],
]

KING_EG_PST = [
    [-50, -40, -30, -20, -20, -30, -40, -50],
    [-30, -20, -10,   0,   0, -10, -20, -30],
    [-30, -10,  20,  30,  30,  20, -10, -30],
    [-30, -10,  30,  40,  40,  30, -10, -30],
    [-30, -10,  30,  40,  40,  30, -10, -30],
    [-30, -10,  20,  30,  30,  20, -10, -30],
    [-30, -30,   0,   0,   0,   0, -30, -30],
    [-50, -30, -30, -30, -30, -30, -30, -50],
]


PST = {
    "P": PAWN_PST,
    "N": KNIGHT_PST,
    "B": BISHOP_PST,
    "R": ROOK_PST,
    "Q": QUEEN_PST,
    "K": KING_MG_PST,
}
def overall_evaluation(game):
    """returns a negative number if black is winning and positive of white is winning"""
    material_advantage = 0
    board = game.board
    for row_pos,r in enumerate(board):
        for col_pos,square in enumerate(r):
            if square != "":

                piece = kind_of(square)
                color = color_of(square)
                pst_row = row_pos if color == "W" else 7 - row_pos
                material_advantage += PIECE_VALUES[piece]*COLOR_COEFFICIENT[color]
                material_advantage += PST[piece][pst_row][col_pos]*COLOR_COEFFICIENT[color]


    for color in ("W", "B"):
        if king_is_castled(board, color):
            material_advantage += 40 * COLOR_COEFFICIENT[color]





    return material_advantage






def one_move_search(game):
    best_move = None
    side = game.turn

    move_eval= {}

    legals = game.legal_moves()

    for index, move in enumerate(legals):
        hypothetical_game = copy.deepcopy(game)
        hypothetical_game.play_move(move)
        move_eval[index] = overall_evaluation(hypothetical_game)

    if side == "W":
        best_move = legals[max(move_eval,key=move_eval.get)]
    else:
        best_move = legals[min(move_eval,key=move_eval.get)]

    return best_move

def minimax(game,depth,alpha=float('-inf'),beta=float('inf')):
    legals = game.legal_moves(first_only=(depth == 0))
    side = game.turn


    if not legals:
        check = movegen.in_check(game.board,side)
        if check:
            return (-10000-depth if side =="W" else 10000+depth), None
        else:
            return 0, None
    if depth == 0:
        return overall_evaluation(game), None

    def capture_value(move):
        row, col = move.to_square
        target = game.board[row][col]
        if target == "":
            return 0
        return PIECE_VALUES[kind_of(target)]



    legals.sort(key=capture_value,reverse=True)




    if side == "W":

        best_eval = float('-inf')
        best_move = None

        for move in legals:
            hypothetical_game = game.copy()
            hypothetical_game.apply_move(move)
            score, b = minimax(hypothetical_game, depth-1,alpha,beta)
            if best_eval < score:
                best_move = move
            alpha = max(alpha,score)
            best_eval = max(best_eval, score)
            if beta <= alpha:
                break


        return best_eval, best_move

    else:

        best_eval = float('inf')
        best_move = None
        for move in legals:
            hypothetical_game = game.copy()
            hypothetical_game.apply_move(move)
            score, b = minimax(hypothetical_game, depth-1,alpha,beta)
            if best_eval > score:
                best_move = move
            best_eval = min(best_eval, score)
            beta = min(beta,score)
            if beta <= alpha:
                break

        return best_eval, best_move


def num_positions(game,depth):
    if depth == 0:
        return 1
    legals = game.legal_moves()
    side = game.turn
    count = 0
    if side == "W":

        for move in legals:
            hypothetical_game = game.copy()
            hypothetical_game.apply_move(move)
            count+= num_positions(hypothetical_game,depth-1)
        return count
    else:
        for move in legals:
            hypothetical_game = game.copy()
            hypothetical_game.apply_move(move)
            count += num_positions(hypothetical_game,depth-1)
        return count
if __name__ == "__main__":
    game_test = game.GameState()


    assert overall_evaluation(game_test) == 0
    game1 = game.GameState()
    assert num_positions(game1,4) == 197281
    print("All tests passed!")