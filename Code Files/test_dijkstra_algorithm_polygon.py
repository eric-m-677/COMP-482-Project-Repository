"""Unit tests for dijkstra_shortest_path.py."""

import math
import unittest

from shapely.geometry import Polygon

from dijkstras_algorithm_polygon import build_path, dijkstra, polygon_to_graph


class TestDijkstra(unittest.TestCase):
    def test_finds_shortest_distances(self):
        graph = {
            "A": [("B", 4), ("C", 2)],
            "B": [("A", 4), ("C", 1), ("D", 5)],
            "C": [("A", 2), ("B", 1), ("D", 8)],
            "D": [("B", 5), ("C", 8)],
        }

        distances, previous = dijkstra(graph, "A")

        self.assertEqual(distances["A"], 0)
        self.assertEqual(distances["B"], 3)
        self.assertEqual(distances["C"], 2)
        self.assertEqual(distances["D"], 8)
        self.assertEqual(previous["B"], "C")

    def test_builds_shortest_path(self):
        graph = {
            "A": [("B", 4), ("C", 2)],
            "B": [("A", 4), ("C", 1), ("D", 5)],
            "C": [("A", 2), ("B", 1), ("D", 8)],
            "D": [("B", 5), ("C", 8)],
        }

        distances, previous = dijkstra(graph, "A")

        self.assertEqual(build_path(previous, "A", "D"), ["A", "C", "B", "D"])
        self.assertEqual(distances["D"], 8)

    def test_unreachable_vertex(self):
        graph = {
            "A": [("B", 2)],
            "B": [("A", 2)],
            "C": [],
        }

        distances, previous = dijkstra(graph, "A")

        self.assertEqual(distances["C"], float("inf"))
        self.assertEqual(build_path(previous, "A", "C"), [])


class TestPolygonToGraph(unittest.TestCase):
    def test_polygon_vertices_are_read_correctly(self):
        polygon = Polygon([(0, 0), (3, 0), (3, 4)])

        graph, coordinates = polygon_to_graph(polygon)

        self.assertEqual(coordinates, [(0.0, 0.0), (3.0, 0.0), (3.0, 4.0)])
        self.assertEqual(set(graph), {"V0", "V1", "V2"})

    def test_polygon_edges_are_bidirectional_and_weighted(self):
        polygon = Polygon([(0, 0), (3, 0), (3, 4)])

        graph, _ = polygon_to_graph(polygon)

        # V0-V1 = 3, V1-V2 = 4, and V2-V0 = 5.
        self.assertIn(("V1", 3.0), graph["V0"])
        self.assertIn(("V0", 3.0), graph["V1"])
        self.assertIn(("V2", 4.0), graph["V1"])
        self.assertIn(("V0", 5.0), graph["V2"])

    def test_dijkstra_uses_polygon_edge_lengths(self):
        polygon = Polygon([(0, 0), (3, 0), (3, 4)])
        graph, _ = polygon_to_graph(polygon)

        distances, previous = dijkstra(graph, "V0")

        self.assertTrue(math.isclose(distances["V1"], 3.0))
        self.assertTrue(math.isclose(distances["V2"], 5.0))
        self.assertEqual(build_path(previous, "V0", "V2"), ["V0", "V2"])


if __name__ == "__main__":
    unittest.main()
