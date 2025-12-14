# 2048 AI: Steepest-Ascent Hill Climbing vs Monte Carlo Tree Search

## Overview
This project implements and compares two artificial intelligence strategies for
playing the game **2048** automatically:

- **Steepest-Ascent Hill Climbing (SAHC)**
- **Monte Carlo Tree Search (MCTS)**

The goal is to evaluate the trade-offs between a fast, heuristic-based local
search method and a probabilistic tree search algorithm under stochastic
conditions.

This work was completed as part of an Artificial Intelligence course project.

---

## Game Description
2048 is a single-player puzzle game played on a 4×4 grid. The player slides tiles
in one of four directions (up, down, left, right). Tiles of the same value merge
when they collide, producing a tile of double value. After each move, a new tile
(2 or 4) appears randomly on the board.

The objective is to maximize the score and reach high-value tiles (ideally 2048
or higher).

---

## Implemented Algorithms

### Steepest-Ascent Hill Climbing (SAHC)
SAHC evaluates all valid moves from the current state and selects the move that
maximizes a heuristic evaluation function. The heuristic considers:
- Number of empty tiles
- Maximum tile value
- Board monotonicity

SAHC is computationally efficient but susceptible to local optima.

### Monte Carlo Tree Search (MCTS)
MCTS builds a probabilistic search tree using repeated random simulations
(rollouts). It balances exploration and exploitation using the Upper Confidence
Bound for Trees (UCT) formula. Each move is selected based on statistics gathered
from simulated future game states.

MCTS achieves stronger performance but at a significantly higher computational
cost.


## Experimental Setup
- Board size: 4×4
- Number of runs per algorithm: 20
- MCTS iterations per move: 200
- Metrics:
  - Average score
  - Maximum tile achieved
  - Standard deviation
  - Runtime per game
  - Win rate (reaching 2048)

---

## Results Summary

### SAHC
- **Average Score:** 4940.8
- **Best Score:** 8172
- **Average Max Tile:** 345.6
- **Runtime:** ~0.045 seconds per game
- **Reached 2048:** 0 / 20

### MCTS
- **Average Score:** 7053.4
- **Best Score:** 16184
- **Average Max Tile:** 537.6
- **Runtime:** ~23 seconds per game
- **Reached 2048:** 0 / 20

MCTS consistently outperformed SAHC in terms of score and tile value, but required
orders of magnitude more computation time.

---

## Key Takeaways
- SAHC is fast and simple but limited by greedy local decisions.
- MCTS produces stronger gameplay through deeper stochastic lookahead.
- The trade-off between computational cost and performance is substantial.
- Achieving 2048 reliably likely requires improved heuristics, deeper rollouts,
  or learning-based approaches.

---

## Future Work
- Improve rollout policy using heuristics instead of random moves
- Incorporate random restarts or simulated annealing for SAHC
- Optimize MCTS performance via pruning or parallel rollouts
- Explore reinforcement learning approaches

---

## Requirements
- Python 3.x
- Standard Python libraries (`math`, `random`, `copy`, `time`, `statistics`)

---

## Author
- Yohan Jee
