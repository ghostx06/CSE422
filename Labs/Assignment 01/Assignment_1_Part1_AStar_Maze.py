import heapq

def manhattan_distance(r1, c1, r2, c2):
    return abs(r1 - r2) + abs(c1 - c2)

def solve_maze(N, M, start, goal, maze):
    start_r, start_c = start
    goal_r, goal_c = goal
    
    initial_h = manhattan_distance(start_r, start_c, goal_r, goal_c)
    pq = [(initial_h, 0, start_r, start_c, "")]
    g_scores = {(start_r, start_c): 0}
    
    directions = [
        (1, 0, 'D'),
        (-1, 0, 'U'),
        (0, 1, 'R'),
        (0, -1, 'L')
    ]
    
    while pq:
        f, g, r, c, path = heapq.heappop(pq)
        
        if (r, c) == (goal_r, goal_c):
            return g, path
        
        if g > g_scores.get((r, c), float('inf')):
            continue
            
        for dr, dc, move_char in directions:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < N and 0 <= nc < M:
                if maze[nr][nc] == '0':
                    new_g = g + 1
                    
                    if new_g < g_scores.get((nr, nc), float('inf')):
                        g_scores[(nr, nc)] = new_g
                        h = manhattan_distance(nr, nc, goal_r, goal_c)
                        new_f = new_g + h
                        heapq.heappush(pq, (new_f, new_g, nr, nc, path + move_char))
                        
    return -1, ""

def main():
    try:
        line = input().strip()
        if not line:
            return
        N, M = map(int, line.split())
        start_r, start_c = map(int, input().split())
        goal_r, goal_c = map(int, input().split())
        
        maze = []
        for _ in range(N):
            maze.append(input().strip())
            
        cost, path = solve_maze(N, M, (start_r, start_c), (goal_r, goal_c), maze)
        
        print(cost)
        if cost != -1:
            print(path)
    except EOFError:
        pass

if __name__ == "__main__":
    main()
