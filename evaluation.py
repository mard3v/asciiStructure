import networkx as nx

def evaluate_structure(ascii_structure):
    """
    Evaluates the ASCII structure based on:
    1. Connectivity - how well the structure forms a single connected component
    2. Path validity - whether paths between key points are valid (no gaps or blockages)
    Both have equal weightage in the final score.
    """
    
    # Convert ASCII structure (list of strings) to a graph
    G = nx.Graph()
    rows, cols = len(ascii_structure), len(ascii_structure[0])
    
    for i in range(rows):
        for j in range(cols):
            if ascii_structure[i][j] != ' ':
                # Add node for each filled cell
                G.add_node((i, j))
                # Connect adjacent non-space cells (4-neighbor connectivity)
                for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                    ni, nj = i + dx, j + dy
                    if 0 <= ni < rows and 0 <= nj < cols and ascii_structure[ni][nj] != ' ':
                        G.add_edge((i, j), (ni, nj))
    
    # --- 1️⃣ Connectivity score ---
    if len(G.nodes) == 0:
        return 0.0  # empty structure
    connectivity_score = 1.0 if nx.is_connected(G) else 1 / nx.number_connected_components(G)
    
    # --- 2️⃣ Path validity score ---
    # Measure how many pairs of nodes are reachable
    total_pairs = 0
    reachable_pairs = 0
    nodes = list(G.nodes)
    for i in range(len(nodes)):
        for j in range(i+1, len(nodes)):
            total_pairs += 1
            try:
                nx.shortest_path(G, nodes[i], nodes[j])
                reachable_pairs += 1
            except nx.NetworkXNoPath:
                continue
    path_validity_score = reachable_pairs / total_pairs if total_pairs > 0 else 0

    # --- Combine scores (equal weight) ---
    final_score = 0.5 * connectivity_score + 0.5 * path_validity_score
    return round(final_score, 3)
