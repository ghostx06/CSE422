from collections import deque

def compute_actual_distances(N, adj_list, goal_node):
    actual_dist = {i: float('inf') for i in range(1, N + 1)}
    actual_dist[goal_node] = 0
    
    queue = deque([goal_node])
    
    while queue:
        curr = queue.popleft()
        for neighbor in adj_list[curr]:
            if actual_dist[neighbor] == float('inf'):
                actual_dist[neighbor] = actual_dist[curr] + 1
                queue.append(neighbor)
                
    return actual_dist

def check_admissibility(N, start_node, goal_node, heuristics, adj_list):
    actual_dist = compute_actual_distances(N, adj_list, goal_node)
    
    inadmissible_nodes = []
    
    for u in range(1, N + 1):
        h_val = heuristics.get(u, 0)
        h_star = actual_dist[u]
        
        if h_val > h_star:
            inadmissible_nodes.append(u)
            
    if len(inadmissible_nodes) == 0:
        return True, []
    else:
        return False, inadmissible_nodes

def main():
    try:
        line = input().strip()
        if not line:
            return
        N, M = map(int, line.split())
        
        start_node, goal_node = map(int, input().split())
        
        heuristics = {}
        for _ in range(N):
            u, h_val = map(int, input().split())
            heuristics[u] = h_val
            
        adj_list = {i: [] for i in range(1, N + 1)}
        for _ in range(M):
            u, v = map(int, input().split())
            adj_list[u].append(v)
            adj_list[v].append(u)
            
        is_admissible, inadmissible_nodes = check_admissibility(N, start_node, goal_node, heuristics, adj_list)
        
        if is_admissible:
            print(1)
        else:
            print(0)
            nodes_str = ", ".join(map(str, inadmissible_nodes[:-1]))
            if len(inadmissible_nodes) > 1:
                nodes_str += f" and {inadmissible_nodes[-1]}"
            else:
                nodes_str = str(inadmissible_nodes[0])
            print(f"Here nodes {nodes_str} are inadmissible.")
            
    except EOFError:
        pass

if __name__ == "__main__":
    main()
