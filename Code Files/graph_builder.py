# Inserting nodes (representing medical centers) into graph constructed using OpenStreetMap data

import networkx as nx
import osmnx as ox
from shapely.geometry import Point

from osm_loader import build_region_graph

# Define function for adding node (for representing medical center)
def add_node(
    G: nx.MultiDiGraph,
    node_id,
    lon: float,
    lat: float,
    name: str,
    address: str = "",
    node_type: str = "custom"
) -> nx.MultiDiGraph:
    G_new = G.copy()

    # Define nearest existing street graph node using coordinates
    nearest_node = ox.distance.nearest_nodes(G_new, X=lon, Y=lat)

    # Add node
    G_new.add_node(
        node_id,
        x=lon,
        y=lat,
        name=name,
        address=address,
        node_type=node_type
    )

    # Determine distance between node being added and nearest existing street node
    dist = ox.distance.great_circle(
        lat,
        lon,
        G_new.nodes[nearest_node]["y"],
        G_new.nodes[nearest_node]["x"]
    )

    # Define edge attributes for introducing new edges to connect new node to nearest existing street node
    edge_attrs = {
        "length": float(dist),
        "highway": "service",
        "oneway": False
    }

    # Add edges
    G_new.add_edge(node_id, nearest_node, **edge_attrs)
    G_new.add_edge(nearest_node, node_id, **edge_attrs)

    return G_new

# Define function for assembling graph with nodes representing medical centers included
def build_simulation_graph() -> nx.MultiDiGraph:
    G_current = build_region_graph()

    G_current = add_node(
        G_current,
        node_id="dignity_health_medical_center",
        lon=-118.533892,
        lat=34.220009,
        name="Dignity Health Medical Center",
        node_type="medical center"
    )

    G_current = add_node(
        G_current,
        node_id="valley_urgent_care",
        lon=-118.536386,
        lat=34.240198,
        name="Valley Urgent Care",
        node_type="medical center"
    )

    G_current = add_node(
        G_current,
        node_id="exer_urgent_care",
        lon=-118.555181,
        lat=34.234237,
        name="Exer Urgent Care",
        node_type="medical center"
    )

    return G_current

# Define importable simulation graph
if __name__ == "__main__":
    G_sim = build_simulation_graph()
    print(f"Number of current nodes in graph: {len(G_sim.nodes)}")
    print(f"Number of current edges in graph: {len(G_sim.edges)}")
