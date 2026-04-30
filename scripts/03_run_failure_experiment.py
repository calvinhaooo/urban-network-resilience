import pandas as pd

from urban_network_resilience.config import (
    CENTRALITY_PATH,
    FAILURE_RESULTS_PATH,
    STREET_NETWORK_PATH,
)
from urban_network_resilience.experiments import (
    random_node_order,
    run_node_removal_experiment,
)
from urban_network_resilience.graph_io import load_graph, to_simple_graph


def main() -> None:
    raw_graph = load_graph(STREET_NETWORK_PATH)
    graph = to_simple_graph(raw_graph)

    centrality = pd.read_csv(CENTRALITY_PATH)

    targeted_order = centrality["node"].astype(int).tolist()
    random_order = random_node_order(graph, seed=42)

    targeted_results = run_node_removal_experiment(
        graph=graph,
        removal_order=targeted_order,
        strategy="targeted_high_centrality",
        step_size=20,
    )

    random_results = run_node_removal_experiment(
        graph=graph,
        removal_order=random_order,
        strategy="random_failure",
        step_size=20,
    )

    results = pd.concat([targeted_results, random_results], ignore_index=True)

    FAILURE_RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(FAILURE_RESULTS_PATH, index=False)

    print("Finished failure experiment")
    print(results.head())
    print(f"\nSaved to: {FAILURE_RESULTS_PATH}")


if __name__ == "__main__":
    main()