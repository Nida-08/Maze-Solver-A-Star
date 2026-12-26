
import heapq

# Maze representation
# S = Start, G = Goal, # = Wall, . = Empty path

maze = [
    ['S', '.', '.', '#', '.', '.', '.'],
    ['#', '#', '.', '#', '.', '#', '.'],
    ['.', '.', '.', '.', '.', '#', '.'],
    ['.', '#', '#', '#', '.', '#', '.'],
    ['.', '.', '.', '.', '.', '.', 'G']
]

# Find start and goal positions
def find_position(symbol):
    for row in range(len(maze)):
        for col in range(len(maze[0])):
            if maze[row][col] == symbol:
                return (row, col)


# Manhattan distance heuristic
def heuristic(current, goal):
    return abs(current[0] - goal[0]) + abs(current[1] - goal[1])


# Get valid neighboring cells
def get_neighbors(position):
    row, col = position

    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    neighbors = []

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        if (0 <= new_row < len(maze) and
                0 <= new_col < len(maze[0]) and
                maze[new_row][new_col] != '#'):
            neighbors.append((new_row, new_col))

    return neighbors


# A* Search Algorithm
def a_star(start, goal):
    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    g_score = {start: 0}

    while open_set:
        current = heapq.heappop(open_set)[1]

        if current == goal:
            path = []

            while current in came_from:
                path.append(current)
                current = came_from[current]

            path.append(start)
            path.reverse()

            return path

        for neighbor in get_neighbors(current):
            tentative_g = g_score[current] + 1

            if tentative_g < g_score.get(neighbor, float('inf')):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g

                f_score = tentative_g + heuristic(neighbor, goal)

                heapq.heappush(open_set, (f_score, neighbor))

    return None


# Display the maze and shortest path
def display_maze(path):
    display = [row[:] for row in maze]

    if path:
        for row, col in path:
            if display[row][col] not in ('S', 'G'):
                display[row][col] = '*'

    print("\nMaze Solution:")
    for row in display:
        print(" ".join(row))


# Main program
start = find_position('S')
goal = find_position('G')

print("A* Maze Solver")
print("----------------")

path = a_star(start, goal)

if path:
    print("Shortest path found!")
    print("Path length:", len(path) - 1)
    display_maze(path)
else:
    print("No path found. The goal is unreachable.")
