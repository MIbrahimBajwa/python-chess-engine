import game
import board
import random

def print_board(board):
    """Parameters: List with all piece positions
       Returns: Nothing
       Process: It prints a board representation of the position"""
    print("          -----------------------")
    for i in range(1,9):
        print(f"\n{i:^9}", end='')
        for b in range (8):
            print(f" {board[i-1][b]:<2}", end='')

    print("\n\n          1  2  3  4  5  6  7  8")

if __name__ == "__main__":
    game = game.GameState()

    while True:
        try:
            if game.turn == "W":

                print_board(game.board)

                x = input("Which piece to move: ")
                x = x.split(",")

                x = [int(i) for i in x]
                y = input("Where to move: ")
                y = y.split(",")
                y = [int(i) for i in y]

                move = None
                for i in game.legal_moves():
                    if i.from_square == (x[0]-1,x[1]-1) and i.to_square == (y[0]-1,y[1]-1):
                        move = i
                        break



                if move is None:
                    print("Illegal move!")
                    continue



                game.play_move(move)

                if game.status() == "checkmate":
                    print(f"{game.turn} lost!")
                    break
                if game.status() =="stalemate":
                    print("Draw!")
                    break

            else:
                move = game.legal_moves()[random.randint(0,len(game.legal_moves())-1)]
                game.play_move(move)
                if game.status() == "checkmate":
                    print(f"{game.turn} lost!")
                    break
                if game.status() =="stalemate":
                    print("Draw!")
                    break

        except ValueError as e:
            print("Illegal move: ", e)
            continue


