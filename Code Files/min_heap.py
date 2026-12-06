# Implementation of min-heap algorithm

from typing import Any
import networkx as nx

# Define type aliases
IncidentRecord = dict[str, Any]
HeapEntry = tuple[int, int, IncidentRecord]

# Build min-heap list from existing list of heap entries
def heapify_incidents(heap: list[HeapEntry]) -> list[HeapEntry]:
    for index in range((len(heap) // 2) - 1, -1, -1):
        sift_down_incident(heap, index)
    return heap

# Move node at index upward until min-heap property is satisfied
def sift_up_incident(heap: list[HeapEntry], index: int) -> None:
    while index > 0:
        parent = (index - 1) // 2
        if heap[index] < heap[parent]:
            heap[index], heap[parent] = heap[parent], heap[index]
            index = parent
        else:
            break

# Move node at index downward until min-heap property is satisfied
def sift_down_incident(heap: list[HeapEntry], index: int) -> None:
    size = len(heap)
    while True:
        smallest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < size and heap[left] < heap[smallest]:
            smallest = left
        if right < size and heap[right] < heap[smallest]:
            smallest = right

        if smallest != index:
            heap[index], heap[smallest] = heap[smallest], heap[index]
            index = smallest
        else:
            break

# Insert new incident entry into the min-heap
def push_incident(heap: list[HeapEntry], entry: HeapEntry) -> None:
    heap.append(entry)
    sift_up_incident(heap, len(heap) - 1)

# Remove incident entry with the numerically smallest severity score from the min-heap and return entry
def pop_incident(heap: list[HeapEntry]) -> HeapEntry:
    root = heap[0]
    last = heap.pop()
    if heap:
        heap[0] = last
        sift_down_incident(heap, 0)
    return root

# Collect all incident site nodes together from graph with corresponding attributes to extract incident records
def extract_incident_records(G: nx.MultiDiGraph) -> list[IncidentRecord]:
    records: list[IncidentRecord] = []
    for node_id, data in G.nodes(data=True):
        if data.get("node_type") == "incident site":
            records.append(
                {
                    "node_id": node_id,
                    "severity": data.get("severity"),
                    "name": data.get("name", ""),
                    "x": data.get("x"),
                    "y": data.get("y")
                }
            )
    return records

# Convert incident records into min-heap entries that can be sorted based on severity
def build_min_heap(records: list[IncidentRecord]) -> list[HeapEntry]:
    entries: list[HeapEntry] = [
        (int(record["severity"]), index, record)
        for index, record in enumerate(records)
    ]
    return heapify_incidents(entries)

# Return incident records ordered using min-heap ordering
def min_heap_sort(G: nx.MultiDiGraph) -> list[IncidentRecord]:
    records = extract_incident_records(G)
    heap = build_min_heap(records)
    temp_heap = list(heap)
    sorted_records: list[IncidentRecord] = []
    while temp_heap:
        _, _, record = pop_incident(temp_heap)
        sorted_records.append(record)
    return sorted_records



