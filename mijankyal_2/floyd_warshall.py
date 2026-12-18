INF = float("inf")
def floyd_warshall(m):
    n = len(m)
    dp = [row[:] for row in m]
    nxt = [[j if m[i][j] != INF else None for j in range(n)]
           for i in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dp[i][k] + dp[k][j] < dp[i][j]:
                    dp[i][j] = dp[i][k] + dp[k][j]
                    nxt[i][j] = nxt[i][k]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dp[i][k] + dp[k][j] < dp[i][j]:
                    dp[i][j] = -INF
                    nxt[i][j] = None
    return dp, nxt
m = [
    [0, 4, 2, INF],
    [INF, 0, INF, 5],
    [INF, -1, 0, 8],
    [INF, INF, INF, 0]
]
distances, next_nodes = floyd_warshall(m)
print("Կարճագույն հեռավորությունները:")
for row in distances:
    print(row)
print("\nՀաջորդ գագաթները:")
for row in next_nodes:
    print(row)
