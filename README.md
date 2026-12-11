# COMP-482-Project-Repository
## Names: Alejandro Dominguez, Eddy Moussa, Matthew Cabrera, Xavier Lopez, Eric Mazlumyan
### Repository for algorithm design group project

#### Run python3 ten_incident_simulation.py (or python3 one_incident_simulation.py or python3 five_incident_simulation.py) in Terminal and close graph to proceed to next graph (three graphs in total for given simulation)

#### Note: there are three simulations (one_incident_simulation.py, five_incident_simulation.py, and ten_incident_simulation.py) that are run individually

#### Note: the first time running will take ~7 minutes (subsequent times running will take ~10 seconds)

#### Overview of what running python3 ten_incident_simulation.py (or python3 one_incident_simulation.py or python3 five_incident_simulation.py) does: simulates incidents randomly, sorts incidents by severity using min-heap algorithm, saves highest-priority incident, determines nearest medical center to highest-priority incident (Euclidean distance), finds shortest-path from nearest medical center to highest-priority incident using Dijkstra algorithm, finds shortest-path from nearest medical center to highest-priority incident using Bellman-Ford algorithm to verify shortest-path found using Dijkstra algorithm
