"""Unit tests for the unsorted-list priority queue."""

import unittest

import networkx as nx

from unsorted_priority_queue import UnsortedPriorityQueue, sort_incidents_with_queue


class TestUnsortedPriorityQueue(unittest.TestCase):
    def test_dequeue_returns_lowest_priority_first(self):
        queue = UnsortedPriorityQueue()
        queue.insert("lower priority", priority=8)
        queue.insert("highest priority", priority=1)
        queue.insert("middle priority", priority=4)

        results = [queue.dequeue() for _ in range(queue.size())]

        self.assertEqual(
            results,
            [("highest priority", 1), ("middle priority", 4), ("lower priority", 8)],
        )

    def test_peek_returns_minimum_without_removing_it(self):
        queue = UnsortedPriorityQueue()
        queue.insert("later", priority=5)
        queue.insert("first", priority=2)

        self.assertEqual(queue.peek(), ("first", 2))
        self.assertEqual(queue.size(), 2)
        self.assertEqual(queue.dequeue(), ("first", 2))

    def test_equal_priorities_use_insertion_order(self):
        queue = UnsortedPriorityQueue()
        queue.insert("first", priority=3)
        queue.insert("second", priority=3)

        self.assertEqual(queue.dequeue(), ("first", 3))
        self.assertEqual(queue.dequeue(), ("second", 3))

    def test_empty_queue_state_and_errors(self):
        queue = UnsortedPriorityQueue()

        self.assertTrue(queue.is_empty())
        self.assertEqual(queue.size(), 0)
        with self.assertRaises(IndexError):
            queue.peek()
        with self.assertRaises(IndexError):
            queue.dequeue()

    def test_queue_state_updates_after_insert_and_dequeue(self):
        queue = UnsortedPriorityQueue()
        queue.insert("incident", priority=2)

        self.assertFalse(queue.is_empty())
        self.assertEqual(queue.size(), 1)
        queue.dequeue()
        self.assertTrue(queue.is_empty())

    def test_sort_incidents_ignores_non_incident_nodes(self):
        graph = nx.MultiDiGraph()
        graph.add_node("I1", node_type="incident site", severity=70, name="Incident 1", x=0, y=0)
        graph.add_node("I2", node_type="incident site", severity=15, name="Incident 2", x=0, y=0)
        graph.add_node("I3", node_type="incident site", severity=40, name="Incident 3", x=0, y=0)
        graph.add_node("street", node_type="street")

        sorted_incidents = sort_incidents_with_queue(graph)

        self.assertEqual(
            [incident["node_id"] for incident in sorted_incidents],
            ["I2", "I3", "I1"],
        )

    def test_sort_incidents_returns_empty_list_without_incidents(self):
        graph = nx.MultiDiGraph()
        graph.add_node("street", node_type="street")

        self.assertEqual(sort_incidents_with_queue(graph), [])


if __name__ == "__main__":
    unittest.main()
