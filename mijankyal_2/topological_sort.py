from collections import deque
def topological_sort(g):
    deg = {x: 0 for x in g}
    for x in g:
        for y in g[x]:
            deg[y] += 1
    q = deque([x for x in g if deg[x] == 0])
    ans = []
    step = 1
    while q:
        x = q.popleft()
        ans.append(x)
        print(f"Step {step}: {x}")
        for y in g[x]:
            deg[y] -= 1
            if deg[y] == 0:
                q.append(y)
        print("Queue:", list(q))
        step += 1
    if len(ans) == len(g):
        print("\nTopological order:", ans)
    else:
        print("Graph contains a cycle")
g = {
    'A': ['C', 'D'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': ['F', 'G'],
    'E': ['G'],
    'F': ['H'],
    'G': ['H'],
    'H': []
}
topological_sort(g)
