import networkx as nx

def load_workflow(data):
    G = nx.DiGraph()

    for task in data["tasks"]:
        G.add_node(task["id"], time=task["time"])

    for dep in data["dependencies"]:
        G.add_edge(dep[0], dep[1])

    return G