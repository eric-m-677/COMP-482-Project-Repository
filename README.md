# COMP-482-Project-Repository
## Names: Alejandro Dominguez, Eddy Moussa, Matthew Cabrera, Xavier Lopez, Eric Mazlumyan
### COMP 482 Project Repository README

#### Instructions to run project software:
Install Python if not already installed. Python installation can be done through Homebrew.\
Navigate to the project software directory (which is called Code Files).\
Install Python packages if not already installed. The necessary Python packages including the following:
- networkx
- shapely
- osmnx\

Run the first project simulation program (of which there are three) by running the following command in Terminal (or equivalent application):\
python3 one_incident_simulation.py\
Run the second project simulation program by running the following command in Terminal:\
python3 five_incident_simulation.py\
Run the third project simulation program by running the following command in Terminal:\
python3 ten_incident_simulation.py\

#### Please note:
The first time running project software will take about 10 minutes or less (largely due to the required downloading of content from data source OpenStreetMap).\
Subsequent times running project software will take about 30 seconds or less.\
During every project simulation program run, closing of the graph outputted is required to proceed through to program termination.\
During every project simulation program run, there are three graphs and algorithm-related informational details that get outputted.\

#### Generic overview of project software sequence of events once run:
Incidents are randomly simulated, incidents are sorted by severity, the highest-priority incident is saved,\
the nearest medical center to the highest-priority incident is determined,\ 
and the shortest-path from nearest medical center to highest-priority incident is determined.\
