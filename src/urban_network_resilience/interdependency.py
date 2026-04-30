import math
import random

import networkx as nx
import pandas as pd


def select_telecom_sites(
    graph: nx.Graph,
    number_of_sites: int = 120,
    seed: int = 42,
) -> list:
    """
    Select representative telecom access sites from urban nodes.

    In this prototype, telecom sites are sampled from existing urban locations.
    This approximates access points or edge facilities deployed across the city.
    """
    random.seed(seed)
    nodes = list(graph.nodes())

    if number_of_sites > len(nodes):
        raise ValueError("number_of_sites cannot exceed number of graph nodes")

    return random.sample(nodes, number_of_sites)


def _euclidean_distance(graph: nx.Graph, source, target) -> float:
    source_data = graph.nodes[source]
    target_data = graph.nodes[target]

    dx = float(source_data["x"]) - float(target_data["x"])
    dy = float(source_data["y"]) - float(target_data["y"])

    return math.sqrt(dx * dx + dy * dy)


def assign_nearest_telecom_site(
    graph: nx.Graph,
    telecom_sites: list,
) -> pd.DataFrame:
    """
    Assign each urban node to its nearest telecom site.
    """
    records = []

    for urban_node in graph.nodes():
        nearest_site = min(
            telecom_sites,
            key=lambda site: _euclidean_distance(graph, urban_node, site),
        )

        records.append(
            {
                "urban_node": urban_node,
                "telecom_node": nearest_site,
                "distance": _euclidean_distance(graph, urban_node, nearest_site),
            }
        )

    return pd.DataFrame(records)


def urban_nodes_affected_by_telecom_failure(
    dependency_table: pd.DataFrame,
    failed_telecom_nodes: list,
) -> list:
    """
    Return urban nodes that lose telecom support when telecom sites fail.
    """
    affected = dependency_table[
        dependency_table["telecom_node"].isin(failed_telecom_nodes)
    ]

    return affected["urban_node"].tolist()


def simulate_telecom_failure_impact(
    urban_graph: nx.Graph,
    dependency_table: pd.DataFrame,
    failed_telecom_order: list,
    step_size: int = 5,
) -> pd.DataFrame:
    """
    Remove urban nodes affected by telecom failures and measure urban connectivity.
    """
    original_node_count = urban_graph.number_of_nodes()
    records = []

    for start in range(0, len(failed_telecom_order), step_size):
        failed_telecom_nodes = failed_telecom_order[: start + step_size]

        affected_urban_nodes = urban_nodes_affected_by_telecom_failure(
            dependency_table,
            failed_telecom_nodes,
        )

        graph_after_failure = urban_graph.copy()
        graph_after_failure.remove_nodes_from(affected_urban_nodes)

        if graph_after_failure.number_of_nodes() == 0:
            largest_component_ratio = 0.0
        else:
            largest_component = max(
                nx.connected_components(graph_after_failure),
                key=len,
            )
            largest_component_ratio = len(largest_component) / original_node_count

        records.append(
            {
                "failed_telecom_nodes": len(failed_telecom_nodes),
                "affected_urban_nodes": len(affected_urban_nodes),
                "affected_urban_ratio": len(affected_urban_nodes) / original_node_count,
                "remaining_urban_nodes": graph_after_failure.number_of_nodes(),
                "remaining_urban_edges": graph_after_failure.number_of_edges(),
                "largest_component_ratio": largest_component_ratio,
            }
        )

    return pd.DataFrame(records)