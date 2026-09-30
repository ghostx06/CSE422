import heapq
def manhattan(r1, c1, r2, c2):
    return abs(r1-r2)+abs(c1-c2)

def euclidian(r1, c1, r2, c2):
    return ((r1-r2)**2 + (c1-c2)**2)** 0.5

def aStar(grid, start, goal):
    n = len(grid) #row
    m = len(grid[0]) #col

    s_row = start[0]
    s_col = start[1]
    g_row = goal[0]
    g_col = goal[1]

    start_h = manhattan(s_row, s_col, g_row, g_col)
    pq = [(start_h, 0, s_row, s_col, "")]    
    g_scores = {(s_row, s_col) : 0}

    moves = [(-1, 0, 'U'),
             (1, 0, 'D'),
             (0,1, 'R'),
             (0, -1, 'L')
    ]

    while pq:
        f, g, r, c, path = heapq.heappop(pq)
        if (r, c) == (g_row, g_col):
            return g, path
        if g > g_scores.get((r,c), float('inf')):
            continue
        for dr, dc, move_path in moves:
            nr, nc = r+dr, c+dc
            if 0 <= nr < n and 0 <= nc < m:
                if(grid[nr][nc] != '#'):
                    new_g = g+1
                    if new_g < g_scores.get((nr,nc), float('inf')):
                        g_scores[(nr,nc)] = new_g
                        h = manhattan(nr, nc, g_row, g_col)
                        new_f = new_g + h
                        heapq.heappush(pq, (new_f, new_g, nr, nc, path+move_path))
    return -1, ""

