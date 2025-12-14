import random
import copy

class Game2048:
    def __init__(self):
        self.board = [[0]*4 for _ in range(4)]
        self.score = 0
        self.add_tile()
        self.add_tile()

    def add_tile(self):
        empty = [(i, j) for i in range(4) for j in range(4) if self.board[i][j] == 0]
        if empty:
            i, j = random.choice(empty)
            self.board[i][j] = 4 if random.random() < 0.1 else 2

    def compress(self, row):
        new_row = [x for x in row if x != 0]
        new_row += [0] * (4 - len(new_row))
        return new_row

    def merge(self, row):
        for i in range(3):
            if row[i] != 0 and row[i] == row[i+1]:
                row[i] *= 2
                row[i+1] = 0
                self.score += row[i]
        return row

    def move_left(self):
        new = False
        for i in range(4):
            row = self.board[i]
            compressed = self.compress(row)
            merged = self.merge(compressed)
            new_row = self.compress(merged)
            if new_row != row:
                new = True
            self.board[i] = new_row
        if new:
            self.add_tile()
        return new

    def rotate(self):
        self.board = [list(row) for row in zip(*self.board[::-1])]

    def move(self, direction):
        #0=LEFT, 1=UP, 2=RIGHT, 3=DOWN
        rot = direction
        for _ in range(rot):
            self.rotate()
        moved = self.move_left()
        for _ in range((4-rot) % 4):
            self.rotate()
        return moved

    def is_game_over(self):
        for d in range(4):
            copy_game = copy.deepcopy(self)
            if copy_game.move(d):
                return False
        return True
