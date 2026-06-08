
import networkx as nx
import matplotlib.pyplot as plt


def draw_route(graph, path):

    G = nx.DiGraph()

    for source in graph:

        for destination, distance in graph[source]:

            G.add_edge(
                source,
                destination,
                weight=distance
            )

    plt.figure(figsize=(8, 5))

    pos = nx.spring_layout(
        G,
        seed=42
    )

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=2000
    )

    nx.draw_networkx_edges(
        G,
        pos,
        edge_color="blue"
    )

    plt.title(
        "Optimized Route Network"
    )

    return plt
