"""
test_disk_scheduling.py
Unit Test Verification Suite for PT 101 Disk Scheduling Simulator
"""

import unittest
from algorithms import simulate_fcfs, simulate_sstf, simulate_scan, validate_inputs


class TestDiskScheduling(unittest.TestCase):
    def test_case_1_left_sweep(self):
        head = 53
        queue = [98, 183, 37, 122, 14, 124, 65, 67]

        fcfs = simulate_fcfs(head, queue)
        self.assertEqual(fcfs["sequence"], [53, 98, 183, 37, 122, 14, 124, 65, 67])
        self.assertEqual(fcfs["total"], 640)

        sstf = simulate_sstf(head, queue)
        self.assertEqual(sstf["sequence"], [53, 65, 67, 37, 14, 98, 122, 124, 183])
        self.assertEqual(sstf["total"], 236)

        scan = simulate_scan(head, queue, 0, 199, "LEFT")
        self.assertEqual(scan["sequence"], [53, 37, 14, 0, 65, 67, 98, 122, 124, 183])
        self.assertEqual(scan["total"], 236)

    def test_case_2_right_sweep(self):
        head = 50
        queue = [82, 170, 43, 140, 24, 16, 190]

        self.assertEqual(simulate_fcfs(head, queue)["total"], 642)
        self.assertEqual(simulate_sstf(head, queue)["total"], 208)

        scan = simulate_scan(head, queue, 0, 199, "RIGHT")
        self.assertEqual(scan["sequence"], [50, 82, 140, 170, 190, 199, 43, 24, 16])
        self.assertEqual(scan["total"], 332)

    def test_case_3_duplicates_and_validation(self):
        self.assertEqual(simulate_fcfs(100, [100, 25, 175, 25])["total"], 375)

        with self.assertRaises(ValueError):
            validate_inputs("50", "10, 250", "0", "199", "LEFT")


if __name__ == "__main__":
    unittest.main(verbosity=2)