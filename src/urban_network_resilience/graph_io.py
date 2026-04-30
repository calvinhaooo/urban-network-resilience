import networkx as nx
import osmnx as ox


def download_street_network(place_name: str, network_type: str = "drive") -> nx.MultiDiGraph:
    graph = ox.graph_from_place(
        place_name,
        network_type=network_type,
        simplify=True,
    )

    for _, _, _, edge_data in graph.edges(keys=True, data=True):
        edge_data["weight"] = float(edge_data.get("length", 1.0))

    return graph


def save_graph(graph: nx.MultiDiGraph, path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    ox.save_graphml(graph, filepath=path)


def load_graph(path) -> nx.MultiDiGraph:
    return ox.load_graphml(path)


def to_simple_graph(graph: nx.MultiDiGraph) -> nx.Graph:
    undirected = ox.convert.to_undirected(graph)
    simple_graph = nx.Graph()

    for node, node_data in undirected.nodes(data=True):
        simple_graph.add_node(node, **node_data)

    for source, target, edge_data in undirected.edges(data=True):
        weight = float(edge_data.get("length", edge_data.get("weight", 1.0)))

        if simple_graph.has_edge(source, target):
            simple_graph[source][target]["weight"] = min(
                simple_graph[source][target]["weight"],
                weight,
            )
        else:
            simple_graph.add_edge(source, target, weight=weight)

    return simple_graph