"""
algorithms.py
Single import point for the disk scheduling algorithms and input validation.
The implementations live in their own files:
    fcfs.py        - First-Come, First-Served
    sstf.py        - Shortest Seek Time First
    scan.py        - Elevator / SCAN
    validation.py  - Input validation
PT 101 - Platform Technologies Final Project | Batangas State University - CICS
"""

from fcfs import simulate_fcfs
from sstf import simulate_sstf
from scan import simulate_scan
from validation import validate_inputs

__all__ = ["simulate_fcfs", "simulate_sstf", "simulate_scan", "validate_inputs"]
