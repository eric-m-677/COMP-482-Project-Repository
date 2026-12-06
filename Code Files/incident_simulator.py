# Inserting node (representing incident site) into graph using random basis

import random
import networkx as nx
import osmnx as ox

# Define function for generating attribute for new node
def generate_incident_node_id(
    G: nx.MultiDiGraph,
    prefix: str = "incident_",
    width: int = 4,
) -> str:
    index = 1
    while True:
        candidate = f"{prefix}{index:0{width}d}"
        if candidate not in G:
            return candidate
        index += 1

# Define function for adding node representing incident site
def add_incident_node(
    G: nx.MultiDiGraph,
    name: str = "Incident Site",
    address: str = "",
    node_type: str = "incident site",
    rng: random.Random | None = None,
) -> nx.MultiDiGraph:
    generator = rng if rng is not None else random
    G_new = G.copy()

    # Determine unique random severity score (1..100) not already used for simulating triage
    used_severities = {
        data["severity"]
        for _, data in G_new.nodes(data=True)
        if data.get("node_type") == node_type and "severity" in data
    }
    available_severities = [score for score in range(1, 101) if score not in used_severities]
    # Validate accordingly with assumption that there will never be over 100 simultaneous incidents
    if not available_severities:
        raise ValueError("All severity scores already assigned.")
    severity = int(generator.choice(available_severities))

    # Generate unique attribute for new node
    node_id = generate_incident_node_id(G_new)

    # Use graph node as a randomly chosen anchor/reference point to base new node location on
    anchor_node = generator.choice(list(G_new.nodes))
    anchor_data = G_new.nodes[anchor_node]
    lon = float(anchor_data["x"]) + generator.uniform(-0.001, 0.001)
    lat = float(anchor_data["y"]) + generator.uniform(-0.001, 0.001)

    # Define nearest existing graph node using coordinates of new incident site node
    nearest_node = ox.distance.nearest_nodes(G_new, X=lon, Y=lat)

    # Add node
    G_new.add_node(
        node_id,
        x=lon,
        y=lat,
        name=name,
        address=address,
        node_type=node_type,
        severity=severity
    )

    # Determine distance between node being added and nearest existing graph node
    dist = ox.distance.great_circle(
        lat,
        lon,
        G_new.nodes[nearest_node]["y"],
        G_new.nodes[nearest_node]["x"]
    )

    # Define edge attributes for introducing new edges to connect new node to nearest existing graph node
    edge_attrs = {
        "length": float(dist),
        "highway": "service",
        "oneway": False
    }

    # Add edges
    G_new.add_edge(node_id, nearest_node, **edge_attrs)
    G_new.add_edge(nearest_node, node_id, **edge_attrs)

    return G_new
