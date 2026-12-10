"""Unit tests for bellman_ford_algorithm.py."""

from asyncio import graph
import math
import unittest

import networkx as nx
from shapely.geometry import Polygon

from bellman_fords_algorithm import (
    MultiDiGraph_to_graph,
    bellman_ford,
    build_path,
    polygon_to_graph,
)


class TestBellmanFord(unittest.TestCase):
    def test_finds_shortest_distances(self):
        graph = {
            "A": [("B", 1), ("C", 4)],
            "B": [("C", 2)],
            "C": [("D", 1)],
            "D": [],
        }

        distances, previous = bellman_ford(graph, "A")

        self.assertEqual(distances["A"], 0)
        self.assertEqual(distances["B"], 1)
        self.assertEqual(distances["C"], 3)
        self.assertEqual(distances["D"], 4)


        self.assertEqual(previous["B"], "A")
        self.assertEqual(previous["C"], "B")
        self.assertEqual(previous["D"], "C")
        

    def test_negative_edge_without_cycle(self):
        graph = {
            "A": [("B", 1), ("C", 4)],
            "B": [("C", -2)],
            "C": [("D", 1)],
            "D": [],
        }

        distances, previous = bellman_ford(graph, "A")

        self.assertEqual(distances["A"], 0)
        self.assertEqual(distances["B"], 1)
        self.assertEqual(distances["C"], -1)
        self.assertEqual(distances["D"], 0)

        self.assertEqual(previous["B"], "A")
        self.assertEqual(previous["C"], "B")
        self.assertEqual(previous["D"], "C")


    def test_negative_cycle_raises_error(self):
        graph = {
            "A": [("B", 1)],
            "B": [("C", -2)],
            "C": [("A", -1), ("D", 1)],
            "D": [],
        }

        with self.assertRaises(ValueError):
            bellman_ford(graph, "A")

    def test_unreachable_vertex(self):
        graph = {
            "A": [("B", 1)],
            "B": [("C", 2)],
            "C": [("A", 3)],
            "D": [],
        }

        distances, previous = bellman_ford(graph, "A")
        self.assertEqual(distances["D"], float("inf"))
        self.assertEqual(build_path(previous, "A", "D"), [])

    def test_start_vertex_distance_is_zero(self):
        graph = {
            "A": [("B", 1)],
            "B": [("C", 2)],
            "C": [("A", 3)],
        }

        distances, previous = bellman_ford(graph, "A")

        self.assertEqual(distances["A"], 0)
        self.assertIsNone(previous["A"])
        self.assertEqual(build_path(previous, "A", "A"), ["A"])


class TestBuildPath(unittest.TestCase):
    def test_multi_hop_path_is_in_order(self):
        # TODO: hand-write a `previous` dictionary and check the path order.
        previous = {
            "A": None,
            "B": "A",
            "C": "B",
            "D": "C",
        }

        self.assertEqual(build_path(previous, "A", "D"), ["A", "B", "C", "D"])


    def test_destination_not_in_previous(self):
        previous = {
            "A": None,
            "B": "A",
            "C": "B",
        }

        self.assertEqual(build_path(previous, "A", "D"), [])
        self.assertEqual(build_path(previous, "A", "C"), ["A", "B", "C"])

class TestPolygonToGraph(unittest.TestCase):
    def test_vertices_are_read_correctly(self):
        polygon = Polygon([(0, 0), (3, 0), (3, 4)])

        graph, coordinates = polygon_to_graph(polygon)
        
        self.assertEqual(coordinates, [(0.0, 0.0), (3.0, 0.0), (3.0, 4.0)])
        self.assertEqual(set(graph), {"V0", "V1", "V2"})


    def test_edges_are_directed_with_x_difference_weights(self):
        polygon = Polygon([(0, 0), (3, 0), (3, 4)])

        graph, _ = polygon_to_graph(polygon)

        self.assertEqual(len(graph["V0"]), 1)
        self.assertEqual(len(graph["V1"]), 1)
        self.assertEqual(len(graph["V2"]), 1)

        self.assertIn(("V1", 3.0), graph["V0"])
        self.assertIn(("V2", 0.0), graph["V1"])
        self.assertIn(("V0", -3.0), graph["V2"])

        self.assertNotIn(("V0", 3.0), graph["V1"])

    def test_polygon_weights_sum_to_zero(self):
        polygon = Polygon([(0, 0), (4, 0), (5, 3), (2, 5), (0, 3)])

        graph, _ = polygon_to_graph(polygon)

        total = sum(weight for edges in graph.values() for _, weight in edges)

        self.assertTrue(math.isclose(total, 0.0, abs_tol=1e-9))


class TestMultiDiGraphToGraph(unittest.TestCase):
    def test_parallel_edges_are_all_kept(self):
        G = nx.MultiDiGraph()
        G.add_edge("A", "B", length=5)
        G.add_edge("A", "B", length=2)

        graph = MultiDiGraph_to_graph(G)

        self.assertEqual(len(graph["A"]), 2)
        self.assertIn(("B", 5.0), graph["A"])
        self.assertIn(("B", 2.0), graph["A"])
        self.assertEqual(graph["B"], [])

    def test_edges_missing_length_are_skipped(self):
        G = nx.MultiDiGraph()
        G.add_edge("A", "B", length=4)
        G.add_edge("A", "C")

        graph = MultiDiGraph_to_graph(G)

        self.assertEqual(graph["A"], [("B", 4.0)])
        self.assertEqual(graph["C"], [])

if __name__ == "__main__":
    unittest.main()