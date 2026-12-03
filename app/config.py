from os import getenv

from app.ui.alpha_miner_ui.alpha_miner_controller import AlphaMinerController
from app.ui.fuzzy_miner_ui.fuzzy_miner_controller import FuzzyMinerController
from app.ui.genetic_miner_ui.genetic_miner_controller import GeneticMinerController
from app.ui.heuristic_miner_ui.heuristic_miner_controller import (
    HeuristicMinerController,
)
from app.ui.inductive_miner_infrequent_ui.inductive_miner_infrequent_controller import (
    InductiveMinerInfrequentController,
)
from app.ui.inductive_miner_ui.inductive_miner_controller import (
    InductiveMinerController,
)

DOCS_DIR = getenv("PROCESSINTEL_DOCS_DIR", "docs")
ASSETS_DIR = getenv("PROCESSINTEL_ASSETS_DIR", "assets")
DATA_DIR = getenv("PROCESSINTEL_DATA_DIR", "data")

# colon_substitute is used to replace the colon in event names to make them compatible with graphviz.
colon_substitute = "___"

# cluster seperator is used in the Fuzzy Mining algorithm to sepearte the events in the clusters.
cluster_seperator = "---"

# IMPORT FILE CONFIGURATIONS
# --------------------------

# The allowed file extensions for importing data.
import_file_types_mapping = {
    "csv": [".csv"],
    "xes": [".xes"],
}
# List of all allowed file extensions.
import_file_suffixes = [
    suffix for suffixes in import_file_types_mapping.values() for suffix in suffixes
]

# DEMO DATASET CONFIGURATIONS
# ---------------------------

# The path of the demo dataset file.
demo_dataset_path = f"{DATA_DIR}/demo_webshop_orders/demo_webshop_orders.csv"
# The paths of the documentation files of the demo dataset: the description, the statistics and the exploration tips.
demo_dataset_description_path = (
    f"{DOCS_DIR}/demo_webshop_orders/demo_webshop_orders_description.md"
)
demo_dataset_statistics_path = (
    f"{DOCS_DIR}/demo_webshop_orders/demo_webshop_orders_statistics.md"
)
demo_dataset_exploration_path = (
    f"{DOCS_DIR}/demo_webshop_orders/demo_webshop_orders_exploration.md"
)
# The steps of the demo dataset process. Each step has a description file, a wireframe of the screen where its events are created,
# an example order and the activities of the step. The events of the example order are shown as resulting rows in the event log.
demo_dataset_process_steps = [
    (
        f"{DOCS_DIR}/demo_webshop_orders/process/1_order.md",
        f"{DOCS_DIR}/demo_webshop_orders/wireframes/1_order.png",
        "ORD-1018",
        ["Order Received"],
    ),
    (
        f"{DOCS_DIR}/demo_webshop_orders/process/2_payment.md",
        f"{DOCS_DIR}/demo_webshop_orders/wireframes/2_payment.png",
        "ORD-1018",
        ["Verify Payment", "Contact Customer", "Update Payment Details"],
    ),
    (
        f"{DOCS_DIR}/demo_webshop_orders/process/3_warehouse.md",
        f"{DOCS_DIR}/demo_webshop_orders/wireframes/3_warehouse.png",
        "ORD-1018",
        [
            "Check Stock",
            "Reserve Items",
            "Order from Supplier",
            "Receive Goods",
            "Inspect Goods",
            "Pick Items",
            "Pack Order",
            "Send Invoice",
        ],
    ),
    (
        f"{DOCS_DIR}/demo_webshop_orders/process/4_shipping.md",
        f"{DOCS_DIR}/demo_webshop_orders/wireframes/4_shipping.png",
        "ORD-1018",
        ["Create Shipping Label", "Ship Standard", "Ship Express", "Deliver Package"],
    ),
    (
        f"{DOCS_DIR}/demo_webshop_orders/process/5_after_delivery.md",
        f"{DOCS_DIR}/demo_webshop_orders/wireframes/5_after_delivery.png",
        "ORD-1018",
        ["Confirm Receipt", "Request Return", "Issue Refund", "Close Order"],
    ),
]

# GRAPH EXPORT CONFIGURATIONS
# ---------------------------

graph_export_mime_types = {
    "svg": "image/svg",
    "png": "image/png",
    "dot": "text/plain",
}

graph_export_formats = list(map(lambda x: x.upper(), graph_export_mime_types.keys()))

# COLUMN TYPE PREDICTION CONFIGURATIONS
column_types_predictions_values = {
    "time": set(["time", "date", "timestamp"]),
    "event": set(["event", "activity", "action", "task", "operation", "concept:name"]),
    "case": set(
        ["case", "process", "instance", "session", "case:concept:name", "case_id"]
    ),
}

# ALGORITHM CONFIGURATIONS
# ------------------------

# Maps the algorithm names to the route names.
algorithm_mappings = {
    "Heuristic Mining": "heuristic",
    "Fuzzy Mining": "fuzzy",
    "Inductive Mining": "inductive",
    "Alpha Mining": "alpha",
    "Genetic Mining": "genetic",
    "Inductive Mining Infrequent": "inductive infrequent",
}
# Maps the algorithm routes to the paths of the documentation files.
docs_path_mappings = {
    "heuristic": f"{DOCS_DIR}/algorithms/heuristic_miner.md",
    "fuzzy": f"{DOCS_DIR}/algorithms/fuzzy_miner.md",
    "inductive": f"{DOCS_DIR}/algorithms/inductive_miner.md",
    "alpha": f"{DOCS_DIR}/algorithms/alpha_miner.md",
    "genetic": f"{DOCS_DIR}/algorithms/genetic_miner.md",
    "inductive infrequent": f"{DOCS_DIR}/algorithms/inductive_miner_infrequent.md",
}

# Maps the algorithm routes to the controllers.
algorithm_routes = {
    "heuristic": HeuristicMinerController,
    "fuzzy": FuzzyMinerController,
    "inductive": InductiveMinerController,
    "alpha": AlphaMinerController,
    "genetic": GeneticMinerController,
    "inductive infrequent": InductiveMinerInfrequentController,
}
