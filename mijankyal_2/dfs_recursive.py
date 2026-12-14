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
def dfs_recursive(graph,x,visited):
    if visited[x]:
        return
    visited[x]=True
    print(x)
    for n,_ in graph[x]:
        dfs_recursive(graph,n,visited)
visited=[False]*len(graph)
dfs_recursive(graph,0,visited)
    
