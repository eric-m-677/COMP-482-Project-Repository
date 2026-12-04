# Geographical data from OpenStreetMap to be used for simulating algorithms

import osmnx as ox
from shapely.geometry import Polygon

# Define function for street intersections
def find_intersection_lon_lat(G, street_a: str, street_b: str):
    # Store road segments as edges in dataframe
    edges = ox.graph_to_gdfs(G, nodes=False)

    # Define nested function for validation for OpenStreetMap data handling
    def matches_street(val, target: str) -> bool:
        t = target.lower()
        # Determine if street string from OpenStreetMap data matches target street
        if isinstance(val, str):
            return t in val.lower()
        # Determine if street list element from OpenStreetMap data matches target street
        if isinstance(val, list):
            return any(t in s.lower() for s in val)
        return False 

    # Collect road edges together accordingly by street name
    edges_a = edges[edges["name"].apply(lambda v: matches_street(v, street_a))]
    edges_b = edges[edges["name"].apply(lambda v: matches_street(v, street_b))]

    # Collect road endpoints as nodes together accordingly by street
    nodes_a = set(edges_a.index.get_level_values("u")) | set(edges_a.index.get_level_values("v"))
    nodes_b = set(edges_b.index.get_level_values("u")) | set(edges_b.index.get_level_values("v"))

    # Store intersection of nodes from first street and nodes from second street
    shared = nodes_a & nodes_b
    # Extract node ID
    node_id = next(iter(shared))
    # Establish node where first street and second street intersect
    node = G.nodes[node_id]
    return (node["x"], node["y"])

# Define function for enabling importable region graph
def build_region_graph():
    # Load a wide graph containing the four boundary streets using OpenStreetMap-based coordinates
    wide_bbox = (-118.58, 34.19, -118.49, 34.26)
    G_wide = ox.graph_from_bbox(wide_bbox, network_type="drive")
    # Find the four corner intersections of the four boundary streets
    nw_corner = find_intersection_lon_lat(G_wide, "Lassen", "Winnetka")
    ne_corner = find_intersection_lon_lat(G_wide, "Lassen", "Balboa")
    se_corner = find_intersection_lon_lat(G_wide, "Sherman Way", "Balboa")
    sw_corner = find_intersection_lon_lat(G_wide, "Sherman Way", "Winnetka")

    # Establish array of corners
    corners_lon_lat = [nw_corner, ne_corner, se_corner, sw_corner]

    # Create street-bounded polygon
    boundary_polygon = Polygon(corners_lon_lat)
    if not boundary_polygon.is_valid:
        boundary_polygon = boundary_polygon.buffer(0)

    # Extract graph of drivable streets inside street-bounded polygon
    return ox.graph_from_polygon(boundary_polygon, network_type="drive")

# Define importable region graph
if __name__ == "__main__":
    region_polygon = build_region_graph()
    # Print number of nodes and number of edges
    print(f"Number of nodes in region: {len(region_polygon.nodes)}")
    print(f"Number of edges in region: {len(region_polygon.edges)}")
