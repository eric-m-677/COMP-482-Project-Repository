# Simulation of scenario with ten incident sites

import random
import networkx as nx

from graph_builder import build_simulation_graph
from graph_displayer import display_graph
from incident_simulator import add_incident_node
from min_heap import IncidentRecord, min_heap_sort

# Define function for configuring simulation with ten incident sites
def ten_incident_scenario(
    num_incidents: int = 10,
    seed: int | None = 1
) -> nx.MultiDiGraph:
    rng = random.Random(seed)
    G_scenario = build_simulation_graph()

    for i in range(1, num_incidents + 1):
        G_scenario = add_incident_node(
            G_scenario,
            name=f"Incident Site {i}",
            address="",
            node_type="incident site",
            rng=rng
        )

    display_graph(G_scenario)
    return G_scenario

# Define function for displaying incident site severity scores prior to node sorting
def display_unsorted_incidents(G: nx.MultiDiGraph) -> None:
    print("Incident sites prior to sorting:")
    for node_id, data in G.nodes(data=True):
        if data.get("node_type") == "incident site":
            print(
                f"{node_id} ({data.get('name', '')}): "
                f"severity={data.get('severity')} "
                f"({data.get('x'):.5f}, {data.get('y'):.5f})"
            )

# Define function for displaying incident site severity scores after node sorting using min-heap algorithm
def display_sorted_incidents(sorted_incidents: list[IncidentRecord]) -> None:
    print("\nIncident sites sorted using min-heap algorithm based on severity:")
    for rank, incident in enumerate(sorted_incidents, start=1):
        print(
            f"{rank}. {incident['node_id']} ({incident['name']}): "
            f"severity={incident['severity']} "
            f"({incident['x']:.5f}, {incident['y']:.5f})"
        )

if __name__ == "__main__":
    G_ten = ten_incident_scenario(num_incidents=10, seed=1)
    display_unsorted_incidents(G_ten)
    sorted_incidents = min_heap_sort(G_ten)
    display_sorted_incidents(sorted_incidents)

