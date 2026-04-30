from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"

PLACE_NAME = "Delft, Netherlands"

STREET_NETWORK_PATH = PROCESSED_DATA_DIR / "delft_street_network.graphml"
CENTRALITY_PATH = PROCESSED_DATA_DIR / "delft_node_centrality.csv"
FAILURE_RESULTS_PATH = PROCESSED_DATA_DIR / "failure_experiment_results.csv"

TELECOM_SITES_PATH = PROCESSED_DATA_DIR / "telecom_sites.csv"

DEPENDENCY_PATH = PROCESSED_DATA_DIR / "urban_telecom_dependencies.csv"

INTERDEPENDENCY_RESULTS_PATH = PROCESSED_DATA_DIR / "interdependency_experiment_results.csv"