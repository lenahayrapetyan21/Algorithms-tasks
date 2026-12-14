from collections import deque
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}
def bfs_graph(graph,start):
    visited={start}
    q=deque([start])
    result=[]
    while q:
        node=q.popleft()
        result.append(node)
        for next_n in graph[node]:
            if next_n not in visited:
                visited.add(next_n)
                q.append(next_n)
    return result
result=bfs_graph(graph,'A')
print(result)
