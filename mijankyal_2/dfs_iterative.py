graph = {
    0: [(1, 4), (2, 3)],
    1: [(0, 4), (3, 2), (4, 5)],
    2: [(0, 3), (5, 6)],
    3: [(1, 2), (6, 4)],
    4: [(1, 5), (6, 3), (7, 7)],
    5: [(2, 6), (7, 2)],
    6: [(3, 4), (4, 3), (8, 5)],
    7: [(4, 7), (5, 2), (8, 4)],
    8: [(6, 5), (7, 4)]
}
def dfs_iterative(graph,start):
    visited=[False]*len(graph)
    stack=[start]
    while stack:
        x=stack.pop()
        if  visited[x]:
            continue
        visited[x]=True
        print(x)
        for next,_ in graph[x]:
            if not visited[next]:
                stack.append(next)
dfs_iterative(graph,0)
