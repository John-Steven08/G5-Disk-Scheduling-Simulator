# PT 101 – Platform Technologies Final Project
## Topic 4: Disk Scheduling Simulator (FCFS, SSTF, Elevator / SCAN)

**Batangas State University – The National Engineering University (Alangilan Campus)**  
College of Informatics and Computing Sciences | 1st Semester AY 2026–2027

### How to Run
- **Launch GUI Simulator:** `python main.py`
- **Run Automated Tests:** `python test_disk_scheduling.py`

### File Structure
- `algorithms.py` — Core FCFS, SSTF, SCAN implementations and cylinder validation.
- `main.py` — Tkinter GUI, KPI cards, live seek trajectory canvas, and step tables.
- `test_disk_scheduling.py` — Automated unit tests verifying all 3 required test cases.

### Test Case Summary
1. **Test Case 1 (Head=53, Range=0–199, Dir=LEFT, Queue=`98, 183, 37, 122, 14, 124, 65, 67`):**
   - FCFS = `640` cylinders | SSTF = `236` cylinders | SCAN = `236` cylinders
2. **Test Case 2 (Head=50, Range=0–199, Dir=RIGHT, Queue=`82, 170, 43, 140, 24, 16, 190`):**
   - FCFS = `642` cylinders | SSTF = `208` cylinders | SCAN = `332` cylinders
3. **Test Case 3 (Duplicates & Validation):**
   - Head `100`, Queue `100, 25, 175, 25` -> FCFS = `375` cylinders; out-of-range cylinders raise `ValueError`.