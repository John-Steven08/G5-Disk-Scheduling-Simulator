
# Disk Scheduling Simulator

A Python-based GUI application developed for PT 101 – Platform Technologies. It simulates disk scheduling algorithms and compares their performance through a head movement seek trajectory graph and scheduling metrics.

## Scheduling Algorithms

- First Come, First Served (FCFS)
- Shortest Seek Time First (SSTF)
- Elevator / SCAN

## Features

- Interactive Tkinter GUI with simulation controls
- Manual input of disk range, initial head position, SCAN direction, and request queue
- Input validation for cylinder bounds and integer formatting
- Head movement seek trajectory graph with replay animation
- Step-by-step tables showing each head movement and cumulative seek distance
- Total head movement and average seek calculations
- Algorithm performance comparison with best algorithm highlighted
- Quick-fill test cases and automated unit tests

## How to Run

1. Install Python 3.
2. Download or clone the repository.
3. Open the project folder in Visual Studio Code.
4. Run the following command in the terminal to launch the simulator:

```bash
python main.py
```

To run the automated tests:

```bash
python test_disk_scheduling.py
```

No additional Python packages are required.

## File Structure

- `algorithms.py` — Core FCFS, SSTF, and SCAN implementations and cylinder validation.
- `main.py` — Tkinter GUI, KPI cards, seek trajectory graph, and step tables.
- `test_disk_scheduling.py` — Automated unit tests verifying all 3 required test cases.
- `docs/` — User Guide and Testing Report (PDF).
- `screenshots/` — Simulator screenshots used as testing evidence.

## Test Case Summary

1. **Test Case 1 (Head = 53, Range = 0–199, Direction = LEFT, Queue = `98, 183, 37, 122, 14, 124, 65, 67`):**
   - FCFS = `640` cylinders | SSTF = `236` cylinders | SCAN = `236` cylinders
2. **Test Case 2 (Head = 50, Range = 0–199, Direction = RIGHT, Queue = `82, 170, 43, 140, 24, 16, 190`):**
   - FCFS = `642` cylinders | SSTF = `208` cylinders | SCAN = `332` cylinders
3. **Test Case 3 (Duplicates & Validation):**
   - Head = `100`, Queue = `100, 25, 175, 25` → FCFS = `375` cylinders; out-of-range cylinders raise `ValueError`.

## Documentation

- [User Guide](docs/User_Guide.pdf)
- [Testing Report](docs/Testing_Report.pdf)
- [Sample Screenshots](screenshots/)

## Project Contributors

- Villanueva, Abegail
- Gutierrez, Lester
- Dimaano, Mark Louie
- Famisaran, John Steven 

## References

- Silberschatz, A., Galvin, P. B., & Gagne, G. (2018).
  Operating System Concepts (10th ed.). Wiley.

- Python Software Foundation. Python Documentation.
  https://docs.python.org/3/

- Python Software Foundation. tkinter — Python interface to Tcl/Tk.
  https://docs.python.org/3/library/tkinter.html

- PT 101 – Platform Technologies course materials.

## Academic Information

**Course:** PT 101 – Platform Technologies  
**Topic:** Topic 4 – Disk Scheduling Simulator (Group 5)  
**Section:** (IT- 2108)  
