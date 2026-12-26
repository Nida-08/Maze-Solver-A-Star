# Maze-Solver-A-Star
Python-based maze solver using the A* search algorithm to find the optimal shortest path.

# Maze Solver Using A* Search

## Description
This project implements the A* search algorithm in Python to find the shortest path through a maze. It uses Manhattan distance as a heuristic function to guide the search efficiently.

## Features
- Represents a maze using a 2D grid.
- Identifies start, goal, and obstacle cells.
- Implements A* search algorithm.
- Uses Manhattan distance heuristic.
- Finds and displays the shortest path.
- Handles unreachable goals.

## Symbols Used
- S: Starting position
- G: Goal position
- #: Wall or obstacle
- .: Empty cell
- *: Shortest path

## Algorithm
A* uses the following evaluation function:

f(n) = g(n) + h(n)

Where:
- g(n) is the cost from the start node.
- h(n) is the estimated distance to the goal.
- f(n) is the total estimated cost.

## Heuristic
Manhattan distance is used:

h(n) = |x1 - x2| + |y1 - y2|

## Technologies Used
- Python 3
- heapq module

## How to Run
1. Download or clone the repository.
2. Open the project folder.
3. Run the following command:

python maze_solver.py

## Testing
- Successfully tested a maze with a reachable goal.
- Successfully tested a maze with an unreachable goal.

## Learning Outcomes
- Understanding the A* search algorithm.
- Working with heuristic functions.
- Using priority queues.
- Finding optimal paths in a grid.
- Handling unreachable destinations.
