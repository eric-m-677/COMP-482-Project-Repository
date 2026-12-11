"""Run Breadth-First Search on a Shapely polygon graph.

Breadth-First Search finds the path with the fewest edges. It does not use
edge weights, so it should not be used to find the shortest geometric distance
when edges have different lengths.
"""

from collections import deque
import math

import networkx as nx
from shapely.geometry import Polygon


def breadth_first_search(graph, start):
    """Return edge distances and previous nodes from ``start``.

    The graph is an adjacency list. Each neighbor entry can be either:

        (neighbor, weight)

    or simply a neighbor node. BFS ignores the weight because every edge is
    treated as having equal cost.
    """
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0

    queue = deque([start])

    while queue:
        current_node = queue.popleft()

        for edge in graph[current_node]:
            neighbor = edge[0] if isinstance(edge, tuple) else edge

            if distances[neighbor] == float("inf"):
                distances[neighbor] = distances[current_node] + 1
                previous[neighbor] = current_node
                queue.append(neighbor)

    return distances, previous


def build_path(previous, start, destination):
    """Rebuild the path from ``start`` to ``destination``."""
    if destination not in previous:
        return []

    path = []
    current_node = destination

    while current_node is not None:
        path.append(current_node)
        current_node = previous[current_node]

    path.reverse()

    if not path or path[0] != start:
        return []

    return path

def path_distance(graph, path):
    """Sum the edge weights (in meters) for BFS-generated path."""
    total_distance = 0.0

    for u, v in zip(path[:-1], path[1:]):
        edge_weight = None
        for edge in graph[u]:
            if isinstance(edge, tuple):
                neighbor, weight = edge[0], edge[1]
                if neighbor == v and weight is not None:
                    weight = float(weight)
                    if not math.isnan(weight) and weight >= 0:
                        if edge_weight is None or weight < edge_weight:
                            edge_weight = weight

        total_distance += edge_weight

    return total_distance

def MultiDiGraph_to_graph(G, weight_attr="length"):
    """Convert a NetworkX MultiDiGraph into a directed adjacency list.

    If multiple directed roads connect the same two nodes, only the smallest
    valid weight is retained. BFS ignores the weight, but retaining it keeps
    this graph format compatible with the Dijkstra implementation.
    """
    graph = {node: [] for node in G.nodes}

    for u in G.nodes:
        shortest_edge_weights = {}

        for _, v, data in G.out_edges(u, data=True):
            weight = data.get(weight_attr)

            if weight is None:
                continue

            weight = float(weight)

            if math.isnan(weight) or weight < 0:
                continue

            if v not in shortest_edge_weights or weight < shortest_edge_weights[v]:
                shortest_edge_weights[v] = weight

        graph[u] = [
            (neighbor, weight)
            for neighbor, weight in shortest_edge_weights.items()
        ]

    return graph


def polygon_to_graph(polygon):
    """Convert a polygon boundary into an undirected weighted graph."""
    coordinates = list(polygon.exterior.coords)

    # Shapely repeats the first coordinate at the end to close the polygon.
    coordinates = coordinates[:-1]

    graph = {f"V{index}": [] for index in range(len(coordinates))}

    for index, current_point in enumerate(coordinates):
        next_index = (index + 1) % len(coordinates)
        next_point = coordinates[next_index]

        weight = math.dist(current_point, next_point)
        current_vertex = f"V{index}"
        next_vertex = f"V{next_index}"

        # BFS ignores weight, but the weight is retained for printing and
        # compatibility with the Dijkstra graph format.
        graph[current_vertex].append((next_vertex, weight))
        graph[next_vertex].append((current_vertex, weight))

    return graph, coordinates


def main():
    polygon = Polygon([
        (0, 0),
        (4, 0),
        (5, 3),
        (2, 5),
        (0, 3),
    ])

    graph, coordinates = polygon_to_graph(polygon)
    start = "V0"
    distances, previous = breadth_first_search(graph, start)

    print("Polygon vertices:")
    for vertex, coordinate in zip(graph, coordinates):
        print(f"  {vertex}: {coordinate}")

    print("\nEdges:")
    printed_edges = set()

    for vertex, edges in graph.items():
        for neighbor, weight in edges:
            edge = frozenset((vertex, neighbor))

            if edge not in printed_edges:
                print(f"  {vertex} <-> {neighbor}: {weight:.2f}")
                printed_edges.add(edge)

    print(f"\nFewest-edge paths from {start}:\n")

    for destination in graph:
        path = build_path(previous, start, destination)

        if not path:
            print(f"  {destination}: unreachable")
        else:
            path_text = " -> ".join(path)
            print(
                f"  {destination}: {path_text} "
                f"(edges: {distances[destination]})"
            )


if __name__ == "__main__":
    main()
