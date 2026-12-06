"""Run Dijkstra's algorithm on the vertices and edges of a Shapely polygon."""

import heapq
import math
import networkx as nx

from shapely.geometry import Polygon


def dijkstra(graph, start):
    """Return the shortest distances and previous nodes from start.

    The graph should be a dictionary in this format:

        {
            "A": [("B", 4), ("C", 2)],
            "B": [("A", 4), ("C", 1)]
        }

    Edge weights must be non-negative.
    """
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0

    # The priority queue stores: (distance_so_far, node)
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        # Ignore an older queue entry if a shorter route was already found.
        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node]:
            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (new_distance, neighbor))

    return distances, previous


def build_path(previous, start, destination):
    """Rebuild the shortest path from start to destination."""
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

def MultiDiGraph_to_graph(G, weight_attr="length"):
    """Convert MultiDiGraph into weighted graph.
    
    Each node gets a list of pairs of neighboring nodes and edge weights
    for roads leading outward. The shortest valid distance is kept
    if there are multiple road edges between the same two nodes."""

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

        graph[u] = [(neighbor, weight) for neighbor, weight in shortest_edge_weights.items()]

    return graph

def polygon_to_graph(polygon):
    """Convert a polygon boundary into an undirected weighted graph.

    Every corner of the polygon becomes a vertex. Every boundary segment
    between neighboring corners becomes an edge. The edge weight is the
    straight-line distance between the two corners.
    """
    coordinates = list(polygon.exterior.coords)

    # Shapely repeats the first coordinate at the end to close the polygon.
    # It should only appear once in the graph.
    coordinates = coordinates[:-1]

    graph = {f"V{index}": [] for index in range(len(coordinates))}

    for index, current_point in enumerate(coordinates):
        next_index = (index + 1) % len(coordinates)
        next_point = coordinates[next_index]

        weight = math.dist(current_point, next_point)
        current_vertex = f"V{index}"
        next_vertex = f"V{next_index}"

        # Add both directions because a polygon boundary can be traveled
        # clockwise or counterclockwise.
        graph[current_vertex].append((next_vertex, weight))
        graph[next_vertex].append((current_vertex, weight))

    return graph, coordinates


def main():
    # Polygon vertices are read from this Shapely Polygon.
    polygon = Polygon([
        (0, 0),
        (4, 0),
        (5, 3),
        (2, 5),
        (0, 3),
    ])

    graph, coordinates = polygon_to_graph(polygon)
    start = "V0"
    distances, previous = dijkstra(graph, start)

    print("Polygon vertices:")
    for vertex, coordinate in zip(graph, coordinates):
        print(f"  {vertex}: {coordinate}")

    print(f"\nEdges and weights:")
    for vertex, edges in graph.items():
        for neighbor, weight in edges:
            # Print each undirected edge once.
            if vertex < neighbor:
                print(f"  {vertex} <-> {neighbor}: {weight:.2f}")

    print(f"\nShortest paths from {start}:\n")

    for destination in graph:
        path = build_path(previous, start, destination)

        if not path:
            print(f"{destination}: unreachable")
        else:
            path_text = " -> ".join(path)
            print(f"  {vertex} <-> {neighbor}: {weight:.2f}")

    print(f"\nShortest paths from {start}:\n")

    for destination in graph:
        path = build_path(previous, start, destination)

        if not path:
            print(f"{destination}: unreachable")
        else:
            path_text = " -> ".join(path)
