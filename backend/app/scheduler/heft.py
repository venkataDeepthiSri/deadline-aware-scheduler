import networkx as nx

def compute_rank(G):
    rank = {}

    def dfs(node):
        if node in rank:
            return rank[node]

        successors = list(G.successors(node))

        if not successors:
            rank[node] = G.nodes[node]['time']
        else:
            rank[node] = G.nodes[node]['time'] + max(dfs(s) for s in successors)

        return rank[node]

    for node in reversed(list(nx.topological_sort(G))):
        dfs(node)

    return rank