import networkx as nx
import pandas as pd


def compute_centrality_table(graph: nx.Graph) -> pd.DataFrame:
    degree = nx.degree_centrality(graph)
    betweenness = nx.betweenness_centrality(
        graph,
        weight="weight",
        normalized=True,
    )
    closeness = nx.closeness_centrality(
        graph,
        distance="weight",
    )

    records = []

    for node in graph.nodes:
        records.append(
            {
                "node": node,
                "degree_centrality": degree[node],
                "betweenness_centrality": betweenness[node],
                "closeness_centrality": closeness[node],
            }
        )

    table = pd.DataFrame(records)

    table["importance_score"] = (
        table["degree_centrality"].rank(pct=True)
        + table["betweenness_centrality"].rank(pct=True)
        + table["closeness_centrality"].rank(pct=True)
    ) / 3

    return table.sort_values("importance_score", ascending=False)