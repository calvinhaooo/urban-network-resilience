from urban_network_resilience.config import CENTRALITY_PATH, STREET_NETWORK_PATH
from urban_network_resilience.graph_io import load_graph, to_simple_graph
from urban_network_resilience.metrics import compute_centrality_table


def main() -> None:
    raw_graph = load_graph(STREET_NETWORK_PATH)
    graph = to_simple_graph(raw_graph)

    centrality = compute_centrality_table(graph)

    CENTRALITY_PATH.parent.mkdir(parents=True, exist_ok=True)
    centrality.to_csv(CENTRALITY_PATH, index=False)

    print("Computed centrality metrics")
    print(f"Nodes: {graph.number_of_nodes()}")
    print(f"Edges: {graph.number_of_edges()}")
    print("\nTop 10 critical nodes:")
    print(centrality.head(10))
    print(f"\nSaved to: {CENTRALITY_PATH}")


if __name__ == "__main__":
    main()