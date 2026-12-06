# Implementation for Bellman-Ford algorithm

import networkx as nx
from shapely.geometry import Polygon

def polygon_to_graph(polygon):
    """Convert a polygon boundary into a directed weighted graph.

    Every corner of the polygon becomes a vertex. Every boundary segment
    between neighboring corners becomes a directed edge. The edge weight is the
    x-coordinate distance between the two corners.
    """
    coordinates = list(polygon.exterior.coords)

    # Shapely repeats the first coordinate at the end to close the polygon.
    # It should only appear once in the graph.
    coordinates = coordinates[:-1]

    graph = {f"V{index}": [] for index in range(len(coordinates))}

    for index, current_point in enumerate(coordinates):
        next_index = (index + 1) % len(coordinates)
        next_point = coordinates[next_index]

        # Since Bellman Ford can use either positive or negative edge weights 
        # just find difference between x-coordinates.
        # Dijkstra file's polygon_to_graph method uses math.dist
        # which will always create non negative edges but Bellman-Ford
        # algorithm can use negative edge weights
        weight = next_point[0] - current_point[0]
        current_vertex = f"V{index}"
        next_vertex = f"V{next_index}"

        # Add one direction because graph is directed
        graph[current_vertex].append((next_vertex, weight))

    return graph, coordinates

def MultiDiGraph_to_graph(G, weight="length"):
    """Convert MultiDiGraph into weighted graph.
    
    Each node gets a list of pairs of neighboring nodes and edge weights
    for roads leading outward. If two nodes are connected by multiple
    directed edges, then every edge is kept."""

    graph = {node: [] for node in G.nodes}

    for u, v, _, data in G.edges(keys=True, data=True):
        edge_weight = data.get(weight)
        if edge_weight is None:
            continue
        graph[u].append((v, float(edge_weight)))

    return graph

def bellman_ford(graph, start):
    """
    Bellman-Ford Algorithm can have negative edge weights,
    BUT can't have reachable negative-weight cycles in order
    to find shortest paths
    """

    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0
    # obtain total number of nodes in graph
    nodes = len(graph)

    # Relax all nodes V-1 times using 'relax' as a boolean
    for _ in range(nodes - 1):
        relaxed = False
        for node in graph:
            for neighbor, weight in graph[node]:
                # To only relax reachable nodes
                if distances[node] != float("inf"):
                    currentDistance = distances[node] + weight

                    if currentDistance < distances[neighbor]:
                        distances[neighbor] = currentDistance
                        previous[neighbor] = node

                        relaxed = True
        # If no nodes need to be relaxed then end for loop
        if not relaxed:
            break
    # Since Bellman-Ford's Algorithm can't use reachable negative-weight cycles,
    # check for any to avoid errors and make user aware with error message
    for node in graph:
        for neighbor, weight in graph[node]:
            # checks if negative-weight cycle is reachable
            if distances[node] != float("inf") and distances[node] + weight < distances[neighbor]:
                raise ValueError("ERROR: Graph contains negative-weight cycle")
    return distances, previous

def build_path(previous, start, destination):
    """Rebuild shortest path from start to destination"""
    if destination not in previous:
        return []

    path = []
    current_node = destination

    while current_node is not None:
        path.append(current_node)
        current_node = previous.get(current_node)

    path.reverse()

    if not path or path[0] != start:
        return []

    return path

def main():
    """
    Postive values for graph that are usable
    polygon = Polygon([
        (0, 0),
        (2, 0),
        (7, 9),
        (1, 8),
        (0, 5),
    ])
    """
    """Negative Numbers for graph that are usable"""
    polygon = Polygon([
            (0, 0),
            (2, 5),
            (-2, 3),
            (7, 1),
            (-4, -8),
            (0, 5),
    ])

    start = "V0"
    graph,coordinates = polygon_to_graph(polygon)
    distances, previous = bellman_ford(graph, start)

    print("Polygon vertices:")
    for vertex, coordinate in zip(graph, coordinates):
        print(f"  {vertex}: {coordinate}")
    
    print(f"\nEdges and weights:")
    for vertex, edges in graph.items():
        for neighbor, weight in edges:
            # Print each all directed edges.
            print(f"  {vertex} -> {neighbor}: {weight:.2f}")
    
    print(f"\nShortest paths from {start}:")
    for destination in graph:
        path = build_path(previous, start, destination)
    
        if not path:
            print(f"  {destination}: unreachable")
        else:
            path_text = " -> ".join(path)
            print(f"  {destination}: {path_text} (distance: {distances[destination]:.2f})")

if __name__ == "__main__":
    main()
