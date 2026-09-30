import heapq

def manhattan_heuristic(r1, c1, r2, c2):
    return abs(r1 - r2) + abs(c1 - c2)

def euclidean_heuristic(r1, c1, r2, c2):
    return ((r1 - r2)**2 + (c1 - c2)**2)**0.5

def a_star_grid(grid, start, goal):
    N = len(grid)
    M = len(grid[0])
    
    s_row, s_col = start
    g_row, g_col = goal
    
    start_h = manhattan_heuristic(s_row, s_col, g_row, g_col)
    pq = [(start_h, 0, s_row, s_col, "")]
    g_scores = {(s_row, s_col): 0}
    
    moves = [
        (1, 0, 'D'),
        (-1, 0, 'U'),
        (0, 1, 'R'),
        (0, -1, 'L')
    ]
    
    while pq:
        f, g, r, c, path = heapq.heappop(pq)
        
        if (r, c) == (g_row, g_col):
            return g, path
            
        if g > g_scores.get((r, c), float('inf')):
            continue
            
        for dr, dc, move_char in moves:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < N and 0 <= nc < M:
                if grid[nr][nc] != '#':
                    new_g = g + 1
                    
                    if new_g < g_scores.get((nr, nc), float('inf')):
                        g_scores[(nr, nc)] = new_g
                        h = manhattan_heuristic(nr, nc, g_row, g_col)
                        new_f = new_g + h
                        heapq.heappush(pq, (new_f, new_g, nr, nc, path + move_char))
                        
    return -1, ""

if __name__ == "__main__":
    grid = [
        "###0####",
        "#000000#",
        "###0#00#",
        "#000#00#",
        "#0######",
        "#000000#",
        "#####0##"
    ]
    start = (0, 3)
    goal = (6, 5)
    cost, path = a_star_grid(grid, start, goal)
    print(cost)
    print(path)
