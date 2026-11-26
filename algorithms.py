"""
algorithms.py
Core Disk Scheduling Algorithms (FCFS, SSTF, Elevator / SCAN) and Input Validation
PT 101 - Platform Technologies Final Project | Batangas State University - CICS
"""

from typing import List, Tuple, Dict, Any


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


def validate_inputs(
    head_str: str,
    queue_str: str,
    min_str: str,
    max_str: str,
    direction: str
) -> Tuple[int, List[int], int, int, str]:
    """Validates user inputs against cylinder bounds and integer formatting."""
    try:
        disk_min = int(min_str.strip())
        disk_max = int(max_str.strip())
    except ValueError:
        raise ValueError("Disk minimum and maximum cylinders must be valid integers.")

    if disk_min < 0:
        raise ValueError("Disk minimum cylinder cannot be negative.")
    if disk_min >= disk_max:
        raise ValueError("Disk minimum cylinder must be strictly less than disk maximum cylinder.")

    try:
        initial_head = int(head_str.strip())
    except ValueError:
        raise ValueError("Initial head position must be a valid integer.")

    if not (disk_min <= initial_head <= disk_max):
        raise ValueError(f"Initial head ({initial_head}) must be within [{disk_min}, {disk_max}].")

    tokens = queue_str.replace(",", " ").split()
    if not tokens:
        raise ValueError("Request queue cannot be empty.")

    requests = []
    for tok in tokens:
        try:
            val = int(tok)
        except ValueError:
            raise ValueError(f"Invalid cylinder value in queue: '{tok}'.")
        if not (disk_min <= val <= disk_max):
            raise ValueError(f"Cylinder {val} is outside valid range [{disk_min}, {disk_max}].")
        requests.append(val)

    direction = direction.strip().upper()
    if direction not in ("LEFT", "RIGHT"):
        raise ValueError("Initial SCAN direction must be LEFT or RIGHT.")

    return initial_head, requests, disk_min, disk_max, direction