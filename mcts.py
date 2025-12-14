import math
import random
import copy

UCT_C = math.sqrt(2)

class Node:
    def __init__(self, state, parent=None):
        self.state = state
        self.parent = parent
        self.children = {}
        self.visits = 0
        self.value = 0

    def uct(self):
        if self.visits == 0:
            return float('inf')
        return self.value / self.visits + UCT_C * math.sqrt(math.log(self.parent.visits) / self.visits)

def rollout(state, depth=20):
    from game2048 import Game2048
    temp = copy.deepcopy(state)
    for _ in range(depth):
        moves = [m for m in range(4)]
        random.shuffle(moves)
        moved = False
        for m in moves:
            if temp.move(m):
                moved = True
                break
        if not moved:
            break
    return temp.score

def mcts_move(state, iterations=100):
    root = Node(copy.deepcopy(state))

    for _ in range(iterations):
        node = root

        # 1. Selection
        while node.children:
            node = max(node.children.values(), key=lambda n: n.uct())

        # 2. Expansion
        if node.visits > 0:
            for move in range(4):
                temp = copy.deepcopy(node.state)
                if temp.move(move):
                    node.children[move] = Node(temp, parent=node)

            if node.children:
                node = random.choice(list(node.children.values()))

        # 3. Simulation
        reward = rollout(node.state)

        # 4. Backpropagation
        while node:
            node.visits += 1
            node.value += reward
            node = node.parent

    # choose best child by visits
    if not root.children:
        return None

    best_move = max(root.children.items(), key=lambda x: x[1].visits)[0]
    return best_move

def mcts_play(iterations=100):
    from game2048 import Game2048
    g = Game2048()

    while not g.is_game_over():
        move = mcts_move(g, iterations)
        if move is None:
            break
        g.move(move)

    return g.score, max(max(row) for row in g.board), g.board
