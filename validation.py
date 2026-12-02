"""
validation.py
Input Validation for the Disk Scheduling Simulator
PT 101 - Platform Technologies Final Project | Batangas State University - CICS
"""

from typing import List, Tuple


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
