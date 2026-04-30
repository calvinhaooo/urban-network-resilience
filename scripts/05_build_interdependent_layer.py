import pandas as pd

from urban_network_resilience.config import (
    DEPENDENCY_PATH,
    STREET_NETWORK_PATH,
    TELECOM_SITES_PATH,
)
from urban_network_resilience.graph_io import load_graph, to_simple_graph
from urban_network_resilience.interdependency import (
    assign_nearest_telecom_site,
    select_telecom_sites,
)


def main() -> None:
    raw_graph = load_graph(STREET_NETWORK_PATH)
    urban_graph = to_simple_graph(raw_graph)

    telecom_sites = select_telecom_sites(
        urban_graph,
        number_of_sites=120,
        seed=42,
    )

    telecom_site_table = pd.DataFrame({"telecom_node": telecom_sites})
    dependency_table = assign_nearest_telecom_site(urban_graph, telecom_sites)

    TELECOM_SITES_PATH.parent.mkdir(parents=True, exist_ok=True)

    telecom_site_table.to_csv(TELECOM_SITES_PATH, index=False)
    dependency_table.to_csv(DEPENDENCY_PATH, index=False)

    print("Built interdependent telecom urban layer")
    print(f"Urban nodes: {urban_graph.number_of_nodes()}")
    print(f"Telecom sites: {len(telecom_sites)}")
    print(f"Dependencies: {len(dependency_table)}")
    print(f"Saved telecom sites to: {TELECOM_SITES_PATH}")
    print(f"Saved dependencies to: {DEPENDENCY_PATH}")


if __name__ == "__main__":
    main()