import pygame
import game
import time
import text_game
import movegen
import random
import engine
import time


start = time.perf_counter()
pygame.init()

screen = pygame.display.set_mode((640, 640))
pygame.display.set_caption("Chess")
font = pygame.font.SysFont(None, 48)
text_surface = font.render("Checkmate!", True, (18, 102, 59))
clock = pygame.time.Clock()
check_sound = pygame.mixer.Sound("sounds/check.wav")
move_sound = pygame.mixer.Sound("sounds/move.wav")
capture_sound = pygame.mixer.Sound("sounds/capture.wav")
LIGHT_SQUARE = (218, 247, 232)
DARK_SQUARE = (18, 102, 59)

#White pieces
white_pawn = pygame.image.load("images/WP.png").convert_alpha()
white_pawn = pygame.transform.smoothscale(white_pawn, (80, 80))

white_rook = pygame.image.load("images/WR.png").convert_alpha()
white_rook = pygame.transform.smoothscale(white_rook, (80, 80))

white_knight = pygame.image.load("images/WN.png").convert_alpha()
white_knight = pygame.transform.smoothscale(white_knight, (80, 80))

white_bishop = pygame.image.load("images/WB.png").convert_alpha()
white_bishop = pygame.transform.smoothscale(white_bishop, (80, 80))

white_queen = pygame.image.load("images/WQ.png").convert_alpha()
white_queen = pygame.transform.smoothscale(white_queen, (80, 80))

white_king = pygame.image.load("images/WK.png").convert_alpha()
white_king = pygame.transform.smoothscale(white_king, (80, 80))


# Black pieces
black_pawn = pygame.image.load("images/BP.png").convert_alpha()
black_pawn = pygame.transform.smoothscale(black_pawn, (80, 80))

black_rook = pygame.image.load("images/BR.png").convert_alpha()
black_rook = pygame.transform.smoothscale(black_rook, (80, 80))

black_knight = pygame.image.load("images/BN.png").convert_alpha()
black_knight = pygame.transform.smoothscale(black_knight, (80, 80))

black_bishop = pygame.image.load("images/BB.png").convert_alpha()
black_bishop = pygame.transform.smoothscale(black_bishop, (80, 80))

black_queen = pygame.image.load("images/BQ.png").convert_alpha()
black_queen = pygame.transform.smoothscale(black_queen, (80, 80))

black_king = pygame.image.load("images/BK.png").convert_alpha()
black_king = pygame.transform.smoothscale(black_king, (80, 80))

piece_images = {
    "WP": white_pawn,
    "WR": white_rook,
    "WN": white_knight,
    "WB": white_bishop,
    "WQ": white_queen,
    "WK": white_king,
    "BP": black_pawn,
    "BR": black_rook,
    "BN": black_knight,
    "BB": black_bishop,
    "BQ": black_queen,
    "BK": black_king
}


FPS = 60

running = True



def cords_converter(tuple):
    """
    Given any click coordinate as a tuple on the chess board, it converts it to its corresponding row and column on the chess board list representation
    """
    c, r = tuple
    return r//80, c//80

def draw_squares():
    for r in range(8):
        for c in range(8):
            tracker = r + c
            if tracker % 2 == 0:
                pygame.draw.rect(screen,LIGHT_SQUARE,(c*80,r*80,80,80))
            else:
                pygame.draw.rect(screen,DARK_SQUARE,(c*80,r*80,80,80))

def draw_board(board):
    """
    Draws the pieces of any board
    """

    for r_index,r in enumerate(board):
        for c_index, square in enumerate(r):
            if square == "":
                pass
            else:
                screen.blit(piece_images[square], (c_index*80,r_index*80 ))

def draw_selection_square(tuple, match):
    """ Draws a square around the selected piece and its legal moves
    """
    r, c = tuple
    for moves in match.piece_legal_moves(match.board, r, c):
        row, col = moves.to_square
        pygame.draw.circle(screen, (130, 140, 150), (col*80+40, row*80+40), 10)
    c = 80*c
    r = 80*r
    pygame.draw.rect(screen, (232, 176, 75), (c, r, 80, 80), 5)



def end_screen():
    """
    Draws the end screen
    """
    screen.fill("white")

    screen.blit(text_surface, (200, 300))








click_cycle = []
match = game.GameState()




#####depth (change this constant to make it play at varying depths: note that depth 6 and stronger is slow)
depth = 5






while running:


        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                running = False

            if match.turn == "W":

                if event.type == pygame.MOUSEBUTTONDOWN:



                    click_cycle.append(cords_converter(event.pos))

                    if len(click_cycle) == 2:

                        r,c = click_cycle[0]

                        r2,c2 = click_cycle[1]

                        move = None

                        for i in match.legal_moves():

                            if i.from_square == (r,c) and i.to_square == (r2,c2):

                                move = i

                                break

                        if move is not None:






                            r, c = move.to_square

                            if match.board[r][c] != "":

                                match.play_move(move)

                                capture_sound.play()

                            else:

                                match.play_move(move)

                                board = match.board

                                if movegen.in_check(board, match.turn):

                                    check_sound.play()

                                else:

                                    move_sound.play()

                            click_cycle=[]

                        else:

                            print("Illegal move!")

                            click_cycle = []

                        if match.status() == "checkmate":

                            print(f"{match.turn} lost!")

                            running = False

                            draw_board(match.board)

                            end_screen()

                            pygame.display.flip()

                            time.sleep(3)

                            break

                        if match.status() =="stalemate":

                            print("Draw!")

                            running = False

                            break
                    draw_squares()
                    draw_board(match.board)
                    pygame.display.flip()





        if match.turn == "B" and running:
            start = time.perf_counter()
            _, move = engine.minimax(match,depth)

            time.sleep(0.5)

            r, c = move.to_square

            if match.board[r][c] != "":
                match.play_move(move)
                capture_sound.play()
            else:
                match.play_move(move)
                board = match.board
                if movegen.in_check(board, match.turn):
                    check_sound.play()

                else:
                    move_sound.play()


            if match.status() == "checkmate":
                print(f"{match.turn} lost!")
                running = False
                draw_board(match.board)
                end_screen()
                pygame.display.flip()
                time.sleep(3)
                break

            if match.status() =="stalemate":
                print("Draw!")
                running = False
                break
            elapsed = time.perf_counter() - start
            print(f"Time to perform move {elapsed:.4f} seconds")

        screen.fill("white")
        draw_squares()
        draw_board(match.board)
        if len(click_cycle)== 1:
            draw_selection_square(click_cycle[0], match)
        pygame.display.flip()
        clock.tick(FPS)







print("Final Game: ")
text_game.print_board(match.board)



pygame.quit()