import pandas as pd

from urban_network_resilience.config import (
    DEPENDENCY_PATH,
    INTERDEPENDENCY_RESULTS_PATH,
    STREET_NETWORK_PATH,
    TELECOM_SITES_PATH,
)
from urban_network_resilience.graph_io import load_graph, to_simple_graph
from urban_network_resilience.interdependency import simulate_telecom_failure_impact


def main() -> None:
    raw_graph = load_graph(STREET_NETWORK_PATH)
    urban_graph = to_simple_graph(raw_graph)

    telecom_sites = pd.read_csv(TELECOM_SITES_PATH)["telecom_node"].astype(int).tolist()
    dependency_table = pd.read_csv(DEPENDENCY_PATH)

    dependency_table["urban_node"] = dependency_table["urban_node"].astype(int)
    dependency_table["telecom_node"] = dependency_table["telecom_node"].astype(int)

    results = simulate_telecom_failure_impact(
        urban_graph=urban_graph,
        dependency_table=dependency_table,
        failed_telecom_order=telecom_sites,
        step_size=5,
    )

    INTERDEPENDENCY_RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(INTERDEPENDENCY_RESULTS_PATH, index=False)

    print("Finished interdependency experiment")
    print(results.head())
    print(f"Saved to: {INTERDEPENDENCY_RESULTS_PATH}")


if __name__ == "__main__":
    main()