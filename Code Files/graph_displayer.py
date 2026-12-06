# Displaying graph used for applying algorithms

import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from graph_builder import build_simulation_graph

def display_graph(G):
    fig, ax = plt.subplots(figsize=(8, 8))
    segments = []
    # Use edges to draw dark gray edge labels that represent distance (in meters)
    for u, v, key, data in G.edges(keys=True, data=True):
        u_data = G.nodes[u]
        v_data = G.nodes[v]
        x1, y1 = u_data["x"], u_data["y"]
        x2, y2 = v_data["x"], v_data["y"]

        segments.append([(x1, y1), (x2, y2)])

        length = data.get("length")
        ax.text(
            0.5 * (x1 + x2),
            0.5 * (y1 + y2),
            f"{length:.0f}",
            fontsize=5,
            color="dimgray",
            ha="center",
            va="center"
        )

    # Draw all edges in dark gray
    ax.add_collection(LineCollection(segments, colors="dimgray", linewidths=0.6))

    # Categorize nodes
    street_x, street_y = [], []
    medical_x, medical_y = [], []
    incident_x, incident_y = [], []

    for _, data in G.nodes(data=True):
        node_type = data.get("node_type")
        if node_type == "medical center":
            medical_x.append(data["x"])
            medical_y.append(data["y"])
        elif node_type == "incident site":
            incident_x.append(data["x"])
            incident_y.append(data["y"])
        else:
            street_x.append(data["x"])
            street_y.append(data["y"])

    # Plot street-related nodes in light gray, medical center nodes in blue, and incident site nodes in red
    if street_x:
        ax.scatter(street_x, street_y, s=8, color="lightgray", zorder=2)
    if medical_x:
        ax.scatter(medical_x, medical_y, s=36, color="blue", zorder=3)
    if incident_x:
        ax.scatter(incident_x, incident_y, s=36, color="red", zorder=4)

    ax.autoscale()
    ax.set_aspect("equal", adjustable="datalim")
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.set_title("Weighted Graph of Northridge Street Network (edge weights in meters)")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    G_sim = build_simulation_graph()
    display_graph(G_sim)
