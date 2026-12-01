# Geographical data from Open Street Map to be used for simulating algorithms

import osmnx as ox
from shapely.geometry import Polygon

# Geocode the four corner intersections where boundary streets meet
nw_lat, nw_lon = ox.geocode("Lassen St & Winnetka Ave, Los Angeles, CA")
ne_lat, ne_lon = ox.geocode("Lassen St & Balboa Blvd, Los Angeles, CA")
se_lat, se_lon = ox.geocode("Sherman Way & Balboa Blvd, Los Angeles, CA")
sw_lat, sw_lon = ox.geocode("Sherman Way & Winnetka Ave, Los Angeles, CA")

# Establish array of corners
corners_lon_lat = [
    (nw_lon, nw_lat), # NW: Lassen St & Winnetka Ave
    (ne_lon, ne_lat), # NE: Lassen St & Balboa Blvd
    (se_lon, se_lat), # SE: Sherman Way & Balboa Blvd
    (sw_lon, sw_lat) # SW: Sherman Way & Winnetka Ave
]

# Create street-bounded polygon
boundary_polygon = Polygon(corners_lon_lat)
if not boundary_polygon.is_valid:
    boundary_polygon = boundary_polygon.buffer(0)

# Extract drivable street network inside street-bounded polygon
region_polygon = ox.graph_from_polygon(boundary_polygon, network_type="drive")

# Print number of nodes and number of edges
print(f"Number of nodes in region: {len(region_polygon.nodes)}")
print(f"Number of edges in region: {len(region_polygon.edges)}")
