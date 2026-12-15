import heapq
def dijkstra(graph, start):
    dist = [float('inf')] * len(graph)
    dist[start] = 0
    pq = [(0, start)]
    while pq:
        cost, node = heapq.heappop(pq)
        if cost > dist[node]:
            continue
        for neighbor, weight in graph[node]:
            new_dist = dist[node] + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))
    return dist
graph = [
    [(1, 4), (2, 1)],  
    [(3, 2)],          
    [(1, 2), (3, 5)],  
    []                 
]
start = 0
print(dijkstra(graph, start))
