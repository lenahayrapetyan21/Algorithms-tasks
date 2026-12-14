from collections import deque
def bfs_canc(grid, skizb, verj):
    tox = len(grid)
    syun = len(grid[0])
    for x, y in (skizb, verj):
        if not (0 <= x < tox and 0 <= y < syun) or grid[x][y] != 0:
            return -1
    uxxutyunner = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    hert = deque([(skizb, 0)])
    aycelac = {skizb}
    while hert:
        (x, y), qayler = hert.popleft()
        if (x, y) == verj:
            return qayler
        for dx, dy in uxxutyunner:
            nx = x + dx
            ny = y + dy
            if 0 <= nx < tox and 0 <= ny < syun:
                nor_ket = (nx, ny)
                if grid[nx][ny] == 0 and nor_ket not in aycelac:
                    aycelac.add(nor_ket)
                    hert.append((nor_ket, qayler + 1))
    return -1
grid = [
    [0, 0, 1, 0],
    [1, 0, 1, 0],
    [0, 0, 0, 0],
    [0, 1, 1, 0]
]
skizb = (0, 0)
verj = (3, 3)
ardyunq = bfs_canc(grid, skizb, verj)
print(ardyunq)
