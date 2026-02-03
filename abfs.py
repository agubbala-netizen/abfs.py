from collections import deque

# Directions: up, down, left, right
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def bfs_with_path(grid, start, goal):
    rows = len(grid)
    cols = len(grid[0])

    # Keep track of visited cells
    visited = [[False] * cols for _ in range(rows)]

    # Queue holds (row, col)
    queue = deque([start])
    visited[start[0]][start[1]] = True

    # Parent map to reconstruct path
    parent = { start: None }

    while queue:
        current = queue.popleft()

        # If we reached the goal, stop
        if current == goal:
            break

        # Explore neighbors
        for dr, dc in directions:
            nr, nc = current[0] + dr, current[1] + dc
            if (0 <= nr < rows and 0 <= nc < cols
                    and not visited[nr][nc] and grid[nr][nc] == 0):
                visited[nr][nc] = True
                queue.append((nr, nc))
                parent[(nr, nc)] = current

    # Reconstruct path
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent.get(node)

    path.reverse()
    return path

# Example grid
# 0 → free
# 1 → obstacle
grid = [
    [0, 0, 1, 0],
    [1, 0, 1, 0],
    [0, 0, 0, 0],
    [0, 1, 1, 0]
]

start = (0, 0)
goal = (3, 3)

path = bfs_with_path(grid, start, goal)

if path:
    print("Shortest Path:", path)
else:
    print("No path found.")
