import networkx as nx
import matplotlib.pyplot as plt

def show_graph(cities, edges, selected):
    G = nx.Graph()
    G.add_nodes_from(cities)
    G.add_edges_from(edges)

    pos = nx.spring_layout(G, seed=42)

    colors = []
    sizes = []
    for c in G.nodes:
        if c in selected:
            colors.append("red")
            sizes.append(2000)
        else:
            colors.append("lightblue")
            sizes.append(1200)

    plt.figure(figsize=(8, 6))
    nx.draw(
        G, pos,
        with_labels=True,
        node_color=colors,
        node_size=sizes,
        font_weight="bold"
    )

    plt.title("Hubs de transport sélectionnés")
    plt.tight_layout()
    plt.pause(0.1)
