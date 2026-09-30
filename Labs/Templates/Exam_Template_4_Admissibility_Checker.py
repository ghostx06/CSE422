from collections import deque

N, GOAL = 6, 6
HEURISTICS = {1: 3, 2: 2, 3: 1, 4: 2, 5: 1, 6: 0}
ADJ = {1: [2, 4], 2: [1, 3], 3: [2, 6, 5], 4: [1, 5], 5: [4, 6, 3], 6: [3, 5]}

def bfs(N, adj, goal):
    dist = {i: float('inf') for i in range(1, N + 1)}
    dist[goal] = 0
    q = deque([goal])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if dist[v] == float('inf'):
                dist[v] = dist[u] + 1
                q.append(v)
    return dist

def is_admissible(heuristics, dist):
    bad = [u for u, h in heuristics.items() if h > dist[u]]
    return len(bad) == 0, bad

if __name__ == "__main__":
    dist = bfs(N, ADJ, GOAL)
    valid, bad = is_admissible(HEURISTICS, dist)
    print(valid, bad)
