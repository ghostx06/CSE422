def is_terminal(node):
    return False

def evaluate(node):
    return 0

def get_children(node):
    return []

def alphabeta(node, depth, alpha, beta, mp):
    if depth == 0 or is_terminal(node):
        return evaluate(node)

    if mp:
        value = float('-inf')
        for child in get_children(node):
            value = max(value, alphabeta(child, depth-1, alpha, beta, False))
            alpha = max(alpha, value)
            if beta <= alpha:
                break
        return value

    else:
        value = float('inf')
        for child in get_children(node):
            value = min(value, alphabeta(child, depth-1, alpha, beta, False))
            beta = min(beta, value)
            if beta <= alpha:
                break
        return value


if __name__ == "__main__":
    root_node = None
    depth = 3
    alpha = float('inf')
    beta = float('-inf')
    best_val = alphabeta(root_node, depth, alpha, beta, True)
    print(f"Best value is {best_val}")