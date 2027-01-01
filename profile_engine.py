import cProfile
import pstats
import engine
import game
g = game.GameState()
cProfile.run("engine.minimax(g, 4)", "profile.out")

stats = pstats.Stats("profile.out")
stats.sort_stats("tottime").print_stats(15)