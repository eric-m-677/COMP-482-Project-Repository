# Simulation of scenario with five incident sites

import math
import random
import networkx as nx

from dijkstras_algorithm_polygon import MultiDiGraph_to_graph as dijkstra_MultiDiGraph_to_graph, build_path as dijkstra_build_path, dijkstra
from bellman_fords_algorithm import MultiDiGraph_to_graph as bellman_ford_MultiDiGraph_to_graph, build_path as bellman_ford_build_path, bellman_ford
from breadth_first_search_polygon import MultiDiGraph_to_graph as bfs_MultiDiGraph_to_graph, build_path as bfs_build_path, path_distance as bfs_path_distance, breadth_first_search
from graph_builder import build_simulation_graph
from graph_displayer import display_graph
from incident_simulator import add_incident_node
from min_heap import IncidentRecord, min_heap_sort
from unsorted_priority_queue import sort_incidents_with_queue

# Define function for configuring simulation with five incident sites
def five_incident_scenario(
    num_incidents: int = 5,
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
    for rank, incident in enumerate(sorted_incidents, start=1):
        print(
            f"{rank}. {incident['node_id']} ({incident['name']}): "
            f"severity={incident['severity']} "
            f"({incident['x']:.5f}, {incident['y']:.5f})"
        )

# Define function for saving incident node with numerically smallest severity score
def get_highest_priority_incident(sorted_incidents: list[IncidentRecord]) -> IncidentRecord:
    return sorted_incidents[0]

# Define function for finding nearest medical center to incident node using Euclidean distance
def find_nearest_medical_center(
    G: nx.MultiDiGraph,
    incident: IncidentRecord,
) -> tuple[str, dict, float]:
    incident_x = float(incident["x"])
    incident_y = float(incident["y"])

    nearest_medical_center_id: str | None = None
    nearest_medical_center_data: dict | None = None
    min_dist = math.inf

    for node_id, data in G.nodes(data=True):
        if data.get("node_type") == "medical center":
            medical_center_x = float(data["x"])
            medical_center_y = float(data["y"])
            dist = math.hypot(medical_center_x - incident_x, medical_center_y - incident_y)
            if dist < min_dist:
                min_dist = dist
                nearest_medical_center_id = node_id
                nearest_medical_center_data = data

    return nearest_medical_center_id, nearest_medical_center_data, min_dist

# Define function for finding shortest-path using Dijkstra algorithm
def find_shortest_path_to_incident_dijkstra(
    G: nx.MultiDiGraph,
    start_node_id: str,
    target_node_id: str,
) -> tuple[float, list]:
    graph = dijkstra_MultiDiGraph_to_graph(G, weight_attr="length")
    distances, previous = dijkstra(graph, start_node_id)
    path = dijkstra_build_path(previous, start_node_id, target_node_id)
    shortest_distance = distances.get(target_node_id, float("inf"))
    return shortest_distance, path

# Define function for finding shortest-path using Bellman-Ford algorithm
def find_shortest_path_to_incident_bellman_ford(
    G: nx.MultiDiGraph,
    start_node_id: str,
    target_node_id: str,
) -> tuple[float, list]:
    graph = bellman_ford_MultiDiGraph_to_graph(G, weight="length")
    distances, previous = bellman_ford(graph, start_node_id)
    path = bellman_ford_build_path(previous, start_node_id, target_node_id)
    shortest_distance = distances.get(target_node_id, float("inf"))
    return shortest_distance, path

# Define function for finding shortest-path using Breadth-First Search algorithm (fewest-edges basis)
def find_shortest_path_to_incident_bfs(
    G: nx.MultiDiGraph,
    start_node_id: str,
    target_node_id: str,
) -> tuple[float, list]:
    graph = bfs_MultiDiGraph_to_graph(G, weight_attr="length")
    _, previous = breadth_first_search(graph, start_node_id)
    path = bfs_build_path(previous, start_node_id, target_node_id)
    fewest_edges_distance = bfs_path_distance(graph, path)
    return fewest_edges_distance, path

if __name__ == "__main__":
    G_five = five_incident_scenario(num_incidents=5, seed=10)
    display_unsorted_incidents(G_five)
    
    sorted_incidents = min_heap_sort(G_five)
    print("\nIncident sites sorted using min-heap algorithm based on severity:")
    display_sorted_incidents(sorted_incidents)
    
    queue_sorted_incidents = sort_incidents_with_queue(G_five)
    print("\nIncident sites sorted using unsorted priority queue based on severity:")
    display_sorted_incidents(queue_sorted_incidents)

    highest_priority_incident: IncidentRecord = get_highest_priority_incident(sorted_incidents)
    target_incident_node_id = highest_priority_incident["node_id"]
    print(
        f"\nSaved target incident node: {target_incident_node_id} "
        f"({highest_priority_incident['name']}) "
        f"with severity={highest_priority_incident['severity']} "
        f"at ({highest_priority_incident['x']:.5f}, {highest_priority_incident['y']:.5f})"
    )

    nearest_med_id, nearest_med_data, euclid_dist = find_nearest_medical_center(
        G_five,
        highest_priority_incident
    )
    print(
        f"Nearest medical center: {nearest_med_id} "
        f"({nearest_med_data.get('name', '')}) "
        f"at ({nearest_med_data['x']:.5f}, {nearest_med_data['y']:.5f}) "
        f"with Euclidean distance={euclid_dist:.6f} coordinate degree units"
    )

    dijkstra_shortest_distance, dijkstra_shortest_path = find_shortest_path_to_incident_dijkstra(
        G_five,
        nearest_med_id,
        target_incident_node_id
    )
    print(f"Shortest path distance (Dijkstra algorithm): {dijkstra_shortest_distance:.2f} meters")

    display_graph(G_five, shortest_path=dijkstra_shortest_path, path_distance=dijkstra_shortest_distance)

    bellman_ford_shortest_distance, bellman_ford_shortest_path = find_shortest_path_to_incident_bellman_ford(
        G_five,
        nearest_med_id,
        target_incident_node_id
    )
    print(f"Shortest path distance (Bellman-Ford algorithm): {bellman_ford_shortest_distance:.2f} meters")

    display_graph(G_five, shortest_path=bellman_ford_shortest_path, path_distance=bellman_ford_shortest_distance)
    
    bfs_shortest_distance, bfs_shortest_path = find_shortest_path_to_incident_bfs(
        G_five,
        nearest_med_id,
        target_incident_node_id
    )
    print(f"Shortest path (in terms of fewest edges) distance (Breadth-First Search algorithm): {bfs_shortest_distance:.2f} meters")

