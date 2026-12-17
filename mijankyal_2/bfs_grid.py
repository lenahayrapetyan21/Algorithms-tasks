
from collections import deque
grid = [
    [0, 0, 1],
    [0, 0, 0],
    [1, 0, 0]
]
start = (0, 0)
end = (2, 2)
directions = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]
queue = deque([start])
visited = []
parent = {start: None}
found = False
rows = len(grid)
cols = len(grid[0])
while queue and not found:
    n = queue.popleft()
    visited.append(n)
    if n == end:
        found = True
        break
    row, col = n
    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc
        if 0 <= new_row < rows and 0 <= new_col < cols:
            neighbor = (new_row, new_col)
            if grid[new_row][new_col] == 0 and neighbor not in parent:
                parent[neighbor] = n
                if neighbor == end:
                    found = True
                    break
                queue.append(neighbor)
path = []
if found:
    n = end
    while n is not None:
        path.append(n)
        n = parent[n]
    path.reverse()
print("Ուսումնասիրված բջիջները:", visited)
print("Գտնված ճանապարհը:", path)
