import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from lib_sync import ClockMap, replay


class FirstFlowTests(unittest.TestCase):
    def test_synthetic_offset_drift_jitter_and_loss(self):
        clock = ClockMap("sensor", "host", 0, 1000000, 100, 1000200)
        events = replay(clock, [(0, 0), (1, 100000), (3, 300002), (4, 1000000)])
        self.assertEqual([e["target_ns"] for e in events], [100, 100110, 300132, 1000200])
        self.assertEqual([e["gap_before"] for e in events], [0, 0, 1, 0])
        self.assertEqual(events[2]["source_ns"], 300002)

    def test_reject_reset_and_non_integer_units(self):
        clock = ClockMap("sensor", "host", 0, 10, 5, 15)
        for samples in ([(0, 11)], [(0, 1.0)], [(0, 8), (1, 1)], [(1, 1), (1, 2)]):
            with self.subTest(samples=samples), self.assertRaises(ValueError):
                replay(clock, samples)

    def test_large_ticks_remain_exact(self):
        tick = 2 ** 60
        self.assertEqual(ClockMap("a", "b", tick, tick + 10, tick, tick + 20)
                         .map_ns(tick + 1), tick + 2)
