
def solve():
    n = int(input())
    p = list(map(int, input().split()))
    s = input().strip()
    L = list(map(int, input().split()))
    
    # Convert to 0-indexed
    p = [x - 1 for x in p]
    
    # Find all cycles
    visited = [False] * n
    cycles = []
    vertex_to_cycle = {}
    
    for i in range(n):
        if not visited[i]:
            cycle = []
            current = i
            while not visited[current]:
                visited[current] = True
                cycle.append(current)
                current = p[current]
            
            cycle_id = len(cycles)
            for pos, v in enumerate(cycle):
                vertex_to_cycle[v] = (cycle_id, pos)
            
            # Build extended prefix sum (duplicate cycle to handle wrap-around)
            extended_cycle = cycle + cycle
            prefix = [0]
            for v in extended_cycle:
                prefix.append(prefix[-1] + (1 if s[v] == '0' else 0))
            
            cycles.append((cycle, prefix))
    
    result = []
    
    for i in range(n):
        if L[i] == 0:
            result.append(0)
            continue
        
        cycle_id, start_pos = vertex_to_cycle[i]
        cycle, prefix = cycles[cycle_id]
        cycle_length = len(cycle)
        cursed_in_cycle = prefix[cycle_length]
        
        # Calculate answer
        if L[i] <= cycle_length:
            count = prefix[start_pos + L[i]] - prefix[start_pos]
        else:
            full_cycles = L[i] // cycle_length
            remaining = L[i] % cycle_length
            
            count = full_cycles * cursed_in_cycle
            count += prefix[start_pos + remaining] - prefix[start_pos]
        
        result.append(count)
    
    print(' '.join(map(str, result)))

t = int(input())
for _ in range(t):
    solve()
