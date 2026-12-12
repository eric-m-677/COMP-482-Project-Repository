"""Unit tests for the incident min-heap implementation."""

import unittest

import networkx as nx

from min_heap import build_min_heap, min_heap_sort, pop_incident, push_incident


def make_incident(node_id, severity):
    return {
        "node_id": node_id,
        "severity": severity,
        "name": f"Incident {node_id}",
        "x": 0.0,
        "y": 0.0,
    }


def make_incident_graph(incidents):
    graph = nx.MultiDiGraph()

    for incident in incidents:
        graph.add_node(
            incident["node_id"],
            node_type="incident site",
            severity=incident["severity"],
            name=incident["name"],
            x=incident["x"],
            y=incident["y"],
        )

    graph.add_node("street", node_type="street")
    return graph


class TestMinHeap(unittest.TestCase):
    def test_build_min_heap_pops_lowest_severity_first(self):
        incidents = [
            make_incident("I1", 70),
            make_incident("I2", 15),
            make_incident("I3", 40),
        ]

        heap = build_min_heap(incidents)
        popped = [
            pop_incident(heap)[2]["node_id"]
            for _ in range(len(heap))
        ]

        self.assertEqual(popped, ["I2", "I3", "I1"])

    def test_push_incident_preserves_min_heap_order(self):
        first = make_incident("I1", 30)
        more_urgent = make_incident("I2", 5)
        heap = [(30, 0, first)]

        push_incident(heap, (5, 1, more_urgent))

        self.assertEqual(pop_incident(heap)[2]["node_id"], "I2")
        self.assertEqual(pop_incident(heap)[2]["node_id"], "I1")

    def test_equal_severity_uses_insertion_order(self):
        first = make_incident("I1", 10)
        second = make_incident("I2", 10)
        heap = build_min_heap([first, second])

        popped = [
            pop_incident(heap)[2]["node_id"]
            for _ in range(len(heap))
        ]

        self.assertEqual(popped, ["I1", "I2"])

    def test_min_heap_sort_returns_incidents_by_severity(self):
        graph = make_incident_graph(
            [
                make_incident("I1", 70),
                make_incident("I2", 15),
                make_incident("I3", 40),
            ]
        )

        sorted_incidents = min_heap_sort(graph)

        self.assertEqual(
            [incident["node_id"] for incident in sorted_incidents],
            ["I2", "I3", "I1"],
        )

    def test_min_heap_sort_returns_empty_list_without_incidents(self):
        graph = nx.MultiDiGraph()
        graph.add_node("street", node_type="street")

        self.assertEqual(min_heap_sort(graph), [])


if __name__ == "__main__":
    unittest.main()