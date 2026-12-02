def parse_input(filename):
    graph = {}
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            node, edges = line.split(':')
            connections = edges.strip().split() if edges.strip() else []
            graph[node.strip()] = connections
    return graph

def count_paths_between(graph, start_node, end_node):
    memo = {}

    def _dfs(current):
        if current in memo:
            return memo[current]
        
        if current == end_node:
            return 1
        
        total = 0
        for neighbor in graph.get(current, []):
            total += _dfs(neighbor)
        
        memo[current] = total
        return total

    return _dfs(start_node)

def solve_part_two(filename):
    graph = parse_input(filename)

    leg1 = count_paths_between(graph, 'svr', 'dac')
    leg2 = count_paths_between(graph, 'dac', 'fft')
    leg3 = count_paths_between(graph, 'fft', 'out')
    
    path_count_order_A = leg1 * leg2 * leg3

    leg1_b = count_paths_between(graph, 'svr', 'fft')
    leg2_b = count_paths_between(graph, 'fft', 'dac') 
    leg3_b = count_paths_between(graph, 'dac', 'out')
    
    path_count_order_B = leg1_b * leg2_b * leg3_b

    total = path_count_order_A + path_count_order_B
    
    print(f"Path A (svr->dac->fft->out): {path_count_order_A}")
    print(f"Path B (svr->fft->dac->out): {path_count_order_B}")
    print(f"Total valid paths: {total}")

solve_part_two('input.txt')