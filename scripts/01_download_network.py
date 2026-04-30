from urban_network_resilience.config import PLACE_NAME, STREET_NETWORK_PATH
from urban_network_resilience.graph_io import download_street_network, save_graph


def main() -> None:
    graph = download_street_network(PLACE_NAME)
    save_graph(graph, STREET_NETWORK_PATH)

    print(f"Downloaded street network: {PLACE_NAME}")
    print(f"Nodes: {graph.number_of_nodes()}")
    print(f"Edges: {graph.number_of_edges()}")
    print(f"Saved to: {STREET_NETWORK_PATH}")


if __name__ == "__main__":
    main()