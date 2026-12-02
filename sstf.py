"""
sstf.py
Shortest Seek Time First (SSTF) Disk Scheduling Algorithm
PT 101 - Platform Technologies Final Project | Batangas State University - CICS
"""

from typing import List, Dict, Any


def simulate_sstf(initial_head: int, requests: List[int]) -> Dict[str, Any]:
    """Shortest Seek Time First (SSTF): Selects the closest pending cylinder next."""
    current = initial_head
    pending = list(requests)
    sequence = [initial_head]
    steps = []
    total = 0

    while pending:
        closest_idx = min(
            range(len(pending)),
            key=lambda i: (abs(pending[i] - current), pending[i])
        )
        next_req = pending.pop(closest_idx)
        movement = abs(next_req - current)
        total += movement
        steps.append({
            "from": current,
            "to": next_req,
            "movement": movement,
            "cumulative": total,
            "note": "I/O Request"
        })
        sequence.append(next_req)
        current = next_req

    return {
        "name": "SSTF (Shortest Seek Time First)",
        "short": "SSTF",
        "sequence": sequence,
        "steps": steps,
        "total": total,
        "avg": total / len(requests) if requests else 0.0
    }
