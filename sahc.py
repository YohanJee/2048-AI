import math
import copy

def evaluate(board):
    empty = sum(row.count(0) for row in board)
    max_tile = max(max(row) for row in board)

    mono = 0
    for row in board:
        for i in range(3):
            if row[i] >= row[i+1]:
                mono += 1

    return empty*4 + math.log(max_tile,2)*2 + mono

def sahc_play(verbose=False):
    from game2048 import Game2048
    g = Game2048()

    while not g.is_game_over():
        best_score = -1
        best_move = None

        for move in range(4):
            temp = copy.deepcopy(g)
            if temp.move(move):
                score = evaluate(temp.board)
                if score > best_score:
                    best_score = score
                    best_move = move
        
        if best_move is None:
            break
        
        g.move(best_move)

    return g.score, max(max(row) for row in g.board), g.board
