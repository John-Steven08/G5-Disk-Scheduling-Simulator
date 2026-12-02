"""
scan.py
Elevator (SCAN) Disk Scheduling Algorithm
PT 101 - Platform Technologies Final Project | Batangas State University - CICS
"""

from typing import List, Dict, Any


def simulate_scan(
    initial_head: int,
    requests: List[int],
    disk_min: int,
    disk_max: int,
    direction: str
) -> Dict[str, Any]:
    """
    Elevator (SCAN): Sweeps in the initial direction, reaches the disk boundary
    (disk_min or disk_max) before reversing, and services remaining requests.
    """
    direction = direction.strip().upper()
    if direction not in ("LEFT", "RIGHT"):
        raise ValueError("Initial SCAN direction must be LEFT or RIGHT.")

    current = initial_head
    sequence = [initial_head]
    steps = []
    total = 0

    left_reqs = sorted([r for r in requests if r < initial_head], reverse=True)
    right_reqs = sorted([r for r in requests if r >= initial_head])

    def move_to(target: int, note: str):
        nonlocal current, total
        movement = abs(target - current)
        total += movement
        steps.append({
            "from": current,
            "to": target,
            "movement": movement,
            "cumulative": total,
            "note": note
        })
        sequence.append(target)
        current = target

    if direction == "LEFT":
        for r in left_reqs:
            move_to(r, "I/O Request")
        if current != disk_min:
            move_to(disk_min, "Boundary Reversal")
        for r in right_reqs:
            move_to(r, "I/O Request")
    else:
        for r in right_reqs:
            move_to(r, "I/O Request")
        if current != disk_max:
            move_to(disk_max, "Boundary Reversal")
        for r in left_reqs:
            move_to(r, "I/O Request")

    return {
        "name": f"SCAN / Elevator (Initial Direction: {direction})",
        "short": "SCAN",
        "sequence": sequence,
        "steps": steps,
        "total": total,
        "avg": total / len(requests) if requests else 0.0
    }
