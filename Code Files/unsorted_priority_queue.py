"""Standalone priority queue implemented with an unsorted Python list.

Lower priority numbers are removed first. For example, priority 1 is removed
before priority 5.
"""

from typing import Any
import networkx as nx

IncidentRecord = dict[str, Any]

class UnsortedPriorityQueue:
    """A minimum-priority queue backed by an unsorted list.

    Insertion is fast because items are appended to the list. Finding the
    minimum requires scanning the list.
    """

    def __init__(self):
        self._items = []
        self._insertion_order = 0

    def insert(self, item, priority):
        """Add an item to the queue in O(1) time."""
        entry = (priority, self._insertion_order, item)
        self._items.append(entry)
        self._insertion_order += 1

    def peek(self):
        """Return the highest-priority item without removing it.

        Lower priority values are considered more important. This operation
        takes O(n) time because the list is unsorted.
        """
        if self.is_empty():
            raise IndexError("peek from an empty priority queue")

        minimum_index = self._find_minimum_index()
        priority, _, item = self._items[minimum_index]
        return item, priority

    def dequeue(self):
        """Remove and return the highest-priority item in O(n) time."""
        if self.is_empty():
            raise IndexError("dequeue from an empty priority queue")

        minimum_index = self._find_minimum_index()
        priority, _, item = self._items.pop(minimum_index)
        return item, priority

    def is_empty(self):
        """Return True when the queue contains no items."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the queue."""
        return len(self._items)

    def _find_minimum_index(self):
        """Return the list index of the highest-priority entry."""
        return min(
            range(len(self._items)),
            key=lambda index: (
                self._items[index][0],  # priority
                self._items[index][1],  # insertion order for ties
            ),
        )


def extract_incident_records(G: nx.MultiDiGraph) -> list[IncidentRecord]:
    """Collect all incident site nodes together from graph with corresponding attributes to extract incident records."""
    records: list[IncidentRecord] = []
    for node_id, data in G.nodes(data=True):
        if data.get("node_type") == "incident site":
            records.append(
                {
                    "node_id": node_id,
                    "severity": data.get("severity"),
                    "name": data.get("name", ""),
                    "x": data.get("x"),
                    "y": data.get("y"),
                }
            )
    return records


def sort_incidents_with_queue(G: nx.MultiDiGraph) -> list[IncidentRecord]:
    """Insert incident records into an unsorted priority queue and dequeue by severity."""
    records = extract_incident_records(G)
    queue = UnsortedPriorityQueue()

    for record in records:
        queue.insert(record, priority=int(record["severity"]))

    sorted_records: list[IncidentRecord] = []
    while not queue.is_empty():
        incident, _ = queue.dequeue()
        sorted_records.append(incident)

    return sorted_records

def main():
    queue = UnsortedPriorityQueue()

    queue.insert("Normal task", priority=3)
    queue.insert("Emergency task", priority=1)
    queue.insert("Low-priority task", priority=5)
    queue.insert("Another emergency task", priority=1)

    print("Next item without removing it:")
    item, priority = queue.peek()
    print(f"  {item} (priority {priority})")

    print("\nRemoving items by priority:")
    while not queue.is_empty():
        item, priority = queue.dequeue()
        print(f"  {item} (priority {priority})")


if __name__ == "__main__":
    main()
