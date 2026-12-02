"""
fcfs.py
First-Come, First-Served (FCFS) Disk Scheduling Algorithm
PT 101 - Platform Technologies Final Project | Batangas State University - CICS
"""

from typing import List, Dict, Any


def simulate_fcfs(initial_head: int, requests: List[int]) -> Dict[str, Any]:
    """First-Come, First-Served (FCFS): Services requests in exact arrival order."""
    current = initial_head
    sequence = [initial_head]
    steps = []
    total = 0

    for req in requests:
        movement = abs(req - current)
        total += movement
        steps.append({
            "from": current,
            "to": req,
            "movement": movement,
            "cumulative": total,
            "note": "I/O Request"
        })
        sequence.append(req)
        current = req

    return {
        "name": "FCFS (First-Come, First-Served)",
        "short": "FCFS",
        "sequence": sequence,
        "steps": steps,
        "total": total,
        "avg": total / len(requests) if requests else 0.0
    }
