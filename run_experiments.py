from sahc import sahc_play
from mcts import mcts_play
import statistics
import time

N = 20

def run_algo(name, func):
    scores = []
    max_tiles = []
    best_score = -1
    best_board = None
    best_max_tile = None
    times = []
    total_start = time.time()
    for _ in range(N):
        run_start = time.time()
        s, m, b = func()
        run_end = time.time()
        scores.append(s)
        max_tiles.append(m)
        times.append(run_end-run_start)
        if s > best_score:
            best_score = s
            best_board = b
            best_max_tile = m
    total_end = time.time()
    total_time = total_end - total_start
    print(f"\n=== {name} ===")
    print("Avg Score:", statistics.mean(scores))
    print("Max Score:", max(scores))
    print("Std Dev:", statistics.stdev(scores))
    print("Avg Max Tile:", statistics.mean(max_tiles))
    print("Max Tiles:", max_tiles)
    print("Reached 2048:", sum(1 for x in max_tiles if x >= 2048), "/", N)

    print("\n=== Timing ===")
    print("Total Time:", total_time, "seconds")
    print("Avg Time Per Game:", statistics.mean(times))
    print("Fastest Game:", min(times))
    print("Slowest Game:", max(times))

    print(f"\nBest Run Score: {best_score}, Max Tile: {best_max_tile}")
    print("Best Final Board:")
    for row in best_board:
        print(row)


run_algo("SAHC", sahc_play)
run_algo("MCTS", lambda: mcts_play(iterations=200))
