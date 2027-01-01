# Python Chess Engine

A chess engine and playable chess game written from scratch in Python. It generates every legal move, searches ahead with minimax and alpha-beta pruning, and plays against you in a pygame window (on the visual_game file).


## Sneak Peak: (depth 3 bot)
![Gameplay](gameplay.gif)

## Features

- **Full legal move generation:** checks, pins, checkmate, stalemate, castling and pawn promotion 
- **Search:** minimax with alpha-beta pruning and captures-first move ordering; checkmate scores prefer faster mates
- **Evaluation:** material plus piece-square tables (citation at bottom), with a small bonus for a castled king
- **Two ways to play:** a pygame GUI with move highlighting and sounds, or a text version in the terminal (the text version has not been connected to the engine, i.e, it is a two player chess game)

## Running it

Requires Python 3 and pygame-ce.

```
pip install pygame-ce
python visual_game.py
```

The engine searches 5 half-moves (plyes) ahead by default (change the depth in `visual_game.py` by changing depth constant before game loop). For the terminal version, run `python text_game.py`.

## How the code is organized

| File | Responsibility |
|---|---|
| `board.py` | Board representation, the `Move` class, and small helpers (no game rules) |
| `movegen.py` | Move generation for every piece, attack detection, check and legal moves |
| `game.py` | `GameState`: the board, turn, castling rights and move application |
| `engine.py` | Evaluation and the minimax / alpha-beta search |
| `visual_game.py` | The pygame interface |
| `text_game.py` | The terminal interface |

Imports only point one way (`board` → `movegen` → `game` → `engine` → interfaces), so the chess logic never depends on the GUI. Each module has its own tests, which run when the file is executed directly (for example, `python movegen.py`).

## Correctness: perft

Perft counts every position reachable in exactly *n* moves from the starting position and compares the count with known correct values. This engine's move generator matches them (this test is visible in engine.py):

| Depth | Positions |
|---|---|
| 1 | 20 |
| 2 | 400 |
| 3 | 8,902 |
| 4 | 197,281 |

## Performance

Time per move at depth 5, approximate averages from games on my laptop:

| Version | Time per move |
|---|---|
| Alpha-beta search, first version | ~300 s |
| + one legal-move generation per position, no re-validation of moves during search, a lightweight `copy()` instead of `deepcopy`, faster attack detection | ~60 s |
| + captures-first move ordering | **~15 s** |

That's roughly a **20× speedup**, with the engine choosing the same moves. Profiling with cProfile showed that legality checking was far more demanding than move generation: in_check function accounted for about 62% of the legal_moves function's time, and nearly half of that was find_king scanning the board on every check. Compared to these, copying positions using the copy method in the GameState class was a very minor cost.

In engine-vs-engine games, depth 3 beat depth 2. Some other games resulted in move repetition (lack of 3 move rule causes this)

## Known limitations

- En passant is not implemented yet
- No threefold-repetition or 50-move draw rules
- Fixed-depth search suffers from the horizon effect: it can stop searching in the middle of an exchange and thus lose material right after (leads to quiescence search)

## Future work

- **Quiescence search** to resolve captures at the end of the search (fixes the horizon effect by checking capture sequences only with a greater depth)
- **Iterative deepening** with a time limit per move
- **Transposition table** to reuse the results for positions reached by different move orders
- **Endgame evaluation:** switch to the endgame king table and reward passed pawns
- En passant and the remaining draw rules

## Credits

- Piece-square tables are based on Tomasz Michniewski's [Simplified Evaluation Function](https://www.chessprogramming.org/Simplified_Evaluation_Function) from the Chess Programming Wiki, with small adjustments.
- Piece images: https://commons.wikimedia.org/wiki/Category:PNG_chess_pieces/Standard_transparent
- Piece sounds: https://youtu.be/uDvvwfHY8dk?si=lfzCCGu2CsmplBq4
