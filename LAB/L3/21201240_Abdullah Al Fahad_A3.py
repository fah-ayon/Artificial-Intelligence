import math

f= open('input.txt', 'r')
pool = f.readline().strip().split(',')
target = f.readline().strip()
student_id = list(map(int, f.readline().strip().split()))

len_tar= len(target) 


#Task1

def calc_weights(target_length, student_id):
    result = [] 
    for i in range(target_length):
        index = len(student_id) - target_length + i 
        result.append(student_id[index])
    return result

def calc_utility(built_sequence, target_seq, weight_arr):
    sequence_len = len(built_sequence)
    target_len = len(target_seq)
    if sequence_len > target_len:
        max_length = sequence_len
    else:
        max_length = target_len

    accumulated_score = 0
    index = 0

    while index < max_length:
        if index < sequence_len:
            gene_ascii = ord(built_sequence[index])
        else:
            gene_ascii = 0
        if index < target_len:
            target_ascii = ord(target_seq[index])
        else:
            target_ascii = 0
        if index < len(weight_arr):
            weight = weight_arr[index]
        else:
            weight = 1

        ascii_diff = abs(gene_ascii - target_ascii)
        weighted = weight * ascii_diff
        accumulated_score += weighted

        index += 1

    return -1 * accumulated_score

def alpha_beta_func(pool, gene_str, target, weights, maximizer, alpha_val, beta_val):
    if len(pool) == 0:
        score = calc_utility(gene_str, target, weights)
        return score, gene_str

    if maximizer:
        max_score = -math.inf
        optimal_seq = ""
        i = 0
        while i < len(pool):
            chosen = pool[i]
            new_gene_str = gene_str + chosen
            new_pool = pool[:i] + pool[i+1:]
            score, sequence = alpha_beta_func(new_pool, new_gene_str, target, weights, False, alpha_val, beta_val)
            if score > max_score:
                max_score, optimal_seq = score, sequence
            alpha_val = max(alpha_val, score)
            if beta_val <= alpha_val:
                break
            i += 1
        return max_score, optimal_seq
    else:
        min_score = math.inf
        optimal_seq = ""
        for position in range(len(pool)):
            selected = pool[position]
            new_gene_str = gene_str + selected
            updated_pool = pool[:position] + pool[position+1:]
            score, sequence = alpha_beta_func(updated_pool, new_gene_str, target, weights, True, alpha_val, beta_val)

            if score < min_score:
                min_score, optimal_seq = score, sequence
            beta_val = min(beta_val, score)
            if beta_val <= alpha_val:
                break
        return min_score, optimal_seq






#Task2


def alpha_beta_with_s(pool, gene_str, target, weights, maximizer, alpha_val, beta_val, student_id, s_position=-1):
    if len(pool) == 0:
        modified_weights = weights[:]
        if s_position != -1:
            booster = (student_id[0] * 10 + student_id[1]) / 100.0
            
            for i in range(s_position, len(modified_weights)):
                modified_weights[i] *= booster
        
        score = calc_utility(gene_str, target, modified_weights)
        
        return score, gene_str

    if maximizer:
        max_score = -math.inf
        optimal_seq = ""
        for i in range(len(pool)):
            chosen = pool[i]
            new_gene_str = gene_str + chosen
            new_pool = pool[:i] + pool[i+1:]
            new_s_position = s_position
            
            if chosen == 'S' and s_position == -1:
                new_s_position = len(gene_str)
            score, sequence = alpha_beta_with_s(new_pool, new_gene_str, target, weights, False, alpha_val, beta_val, student_id, new_s_position)
            
            if score > max_score:
                max_score, optimal_seq = score, sequence
            alpha_val = max(alpha_val, score)
            
            if beta_val <= alpha_val:
                break
        
        return max_score, optimal_seq
    
    else:
        min_score = math.inf
        optimal_seq = ""
        for position in range(len(pool)):
            selected = pool[position]
            new_gene_str = gene_str + selected
            updated_pool = pool[:position] + pool[position+1:]
            score, sequence = alpha_beta_with_s(updated_pool, new_gene_str, target, weights, True, alpha_val, beta_val, student_id, s_position)
            
            if score < min_score:
                min_score, optimal_seq = score, sequence
            beta_val = min(beta_val, score)
            
            if beta_val <= alpha_val:
                break
        
        return min_score, optimal_seq




weights = calc_weights(len(target), student_id)

#For task 1
print("\nTask 1 Output:")
value1, gene1 = alpha_beta_func(pool, "", target, weights, True, -math.inf, math.inf)
print(f"Best gene sequence generated: {gene1}")
print(f"Utility score: {value1}\n")

#For task 2
print("Task 2 Output:")
pool_with_s = pool + ['S']
value2, gene2 = alpha_beta_with_s(pool_with_s, "", target, weights, True, -math.inf, math.inf, student_id)

if value2 > value1:
    print("YES")
else:
    print("NO")
print("With special nucleotide")
print(f"Best gene sequence generated: {gene2}")
print(f"Utility score: {value2}")
