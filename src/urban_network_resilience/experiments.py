import random

import networkx as nx
import pandas as pd


def largest_component_ratio(graph: nx.Graph) -> float:
    if graph.number_of_nodes() == 0:
        return 0.0

    largest_component = max(nx.connected_components(graph), key=len)
    return len(largest_component) / graph.number_of_nodes()


def run_node_removal_experiment(
    graph: nx.Graph,
    removal_order: list[str],
    strategy: str,
    step_size: int = 20,
) -> pd.DataFrame:
    graph_copy = graph.copy()
    original_node_count = graph.number_of_nodes()

    records = []

    for start in range(0, len(removal_order), step_size):
        nodes_to_remove = removal_order[start : start + step_size]
        graph_copy.remove_nodes_from(nodes_to_remove)

        removed_nodes = original_node_count - graph_copy.number_of_nodes()
        removed_ratio = removed_nodes / original_node_count

        records.append(
            {
                "strategy": strategy,
                "removed_nodes": removed_nodes,
                "removed_ratio": removed_ratio,
                "remaining_nodes": graph_copy.number_of_nodes(),
                "remaining_edges": graph_copy.number_of_edges(),
                "largest_component_ratio": largest_component_ratio(graph_copy),
            }
        )

        if graph_copy.number_of_nodes() == 0:
            break

    return pd.DataFrame(records)


def random_node_order(graph: nx.Graph, seed: int = 42) -> list[str]:
    nodes = list(graph.nodes())
    random.seed(seed)
    random.shuffle(nodes)
    return nodes