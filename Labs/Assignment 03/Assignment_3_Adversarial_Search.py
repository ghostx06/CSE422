def calculate_utility(gene, target, base_weights, booster_pos=None, sid_first2=None):
    N = max(len(gene), len(target))
    score = 0.0
    mult = (sid_first2 / 100.0) if sid_first2 is not None else 1.0
    
    for i in range(N):
        g_char = gene[i] if i < len(gene) else ''
        t_char = target[i] if i < len(target) else ''
        
        g_ascii = ord(g_char) if g_char else 0
        t_ascii = ord(t_char) if t_char else 0
        
        if i < len(base_weights):
            w = float(base_weights[i])
            if booster_pos is not None and i >= booster_pos:
                w = w * mult
        else:
            w = 1.0
            
        score += w * abs(g_ascii - t_ascii)
        
    return -score

def minimax_task1(pool, target, weights, is_max, current_gene, alpha, beta):
    if not pool:
        return calculate_utility(current_gene, target, weights), current_gene
        
    if is_max:
        max_eval = float('-inf')
        best_seq = ""
        for i, char in enumerate(pool):
            next_pool = pool[:i] + pool[i+1:]
            eval_val, seq = minimax_task1(next_pool, target, weights, False, current_gene + char, alpha, beta)
            if eval_val > max_eval:
                max_eval = eval_val
                best_seq = seq
            alpha = max(alpha, eval_val)
            if beta <= alpha:
                break
        return max_eval, best_seq
    else:
        min_eval = float('inf')
        best_seq = ""
        for i, char in enumerate(pool):
            next_pool = pool[:i] + pool[i+1:]
            eval_val, seq = minimax_task1(next_pool, target, weights, True, current_gene + char, alpha, beta)
            if eval_val < min_eval:
                min_eval = eval_val
                best_seq = seq
            beta = min(beta, eval_val)
            if beta <= alpha:
                break
        return min_eval, best_seq

def minimax_task2(pool, target, weights, is_max, current_gene, booster_pos, sid_first2, alpha, beta):
    if not pool:
        return calculate_utility(current_gene, target, weights, booster_pos, sid_first2), current_gene
        
    if is_max:
        max_eval = float('-inf')
        best_seq = ""
        for i, char in enumerate(pool):
            next_pool = pool[:i] + pool[i+1:]
            
            next_booster_pos = booster_pos
            if char == 'S' and booster_pos is None:
                next_booster_pos = len(current_gene)
                
            eval_val, seq = minimax_task2(
                next_pool, target, weights, False, current_gene + char,
                next_booster_pos, sid_first2, alpha, beta
            )
            if eval_val > max_eval:
                max_eval = eval_val
                best_seq = seq
            alpha = max(alpha, eval_val)
            if beta <= alpha:
                break
        return max_eval, best_seq
    else:
        min_eval = float('inf')
        best_seq = ""
        for i, char in enumerate(pool):
            next_pool = pool[:i] + pool[i+1:]
            eval_val, seq = minimax_task2(
                next_pool, target, weights, True, current_gene + char,
                booster_pos, sid_first2, alpha, beta
            )
            if eval_val < min_eval:
                min_eval = eval_val
                best_seq = seq
            beta = min(beta, eval_val)
            if beta <= alpha:
                break
        return min_eval, best_seq

def main():
    try:
        pool_str = input().strip()
        if not pool_str:
            return
        pool = [x.strip() for x in pool_str.split(',')]
        target = input().strip()
        sid_str = input().strip()
        sid_digits = list(map(int, sid_str.split()))
        
        weights = sid_digits[-len(target):]
        sid_first2 = sid_digits[0] * 10 + sid_digits[1]
        
        score1, seq1 = minimax_task1(pool, target, weights, True, "", float('-inf'), float('inf'))
        print(f"Best gene sequence generated: {seq1}")
        print(f"Utility score: {score1:.0f}")
        
        pool_with_s = pool + ['S']
        score2, seq2 = minimax_task2(
            pool_with_s, target, weights, True, "", None, sid_first2, float('-inf'), float('inf')
        )
        
        should_use_s = "YES" if score2 > score1 else "NO"
        print(should_use_s)
        print("With special nucleotide")
        print(f"Best gene sequence generated: {seq2}")
        print(f"Utility score: {score2:.2f}")
        
    except EOFError:
        pass

if __name__ == "__main__":
    main()
