def bellman_ford(n, edges, start):
    dist = [float("inf")] * n
    dist[start] = 0
    for _ in range(n - 1):
        changed = False
        for start_n, end_n, weight in edges:
            if dist[start_n] + weight < dist[end_n]:
                dist[end_n] = dist[start_n] + weight
                changed = True
        if not changed:
            break
    for _ in range(n - 1):
        for start_n, end_n, weight in edges:
            if dist[start_n] + weight < dist[end_n]:
                dist[end_n] = float("-inf")
    return dist
n = 6
edges = [
    (0, 1, 4),
    (0, 2, 6),
    (1, 2, 2),
    (1, 3, 5),
    (2, 3, -4),
    (3, 2, 1),
    (3, 4, 3),
    (4, 5, 2)
]
start = 0
result = bellman_ford(n, edges, start)
for i in range(n):
    print("Գագաթ", i, ":", result[i])
