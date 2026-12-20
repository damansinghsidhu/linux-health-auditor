import unittest
from health import parse_meminfo, classify

class HealthTest(unittest.TestCase):
    def test_memory(self):
        self.assertEqual(parse_meminfo("MemTotal: 1000 kB\nMemAvailable: 250 kB"),75.0)
    def test_status(self):
        self.assertEqual([classify(v) for v in (50,80,90,100)],["ok","warning","critical","critical"])
    def test_invalid(self):
        with self.assertRaises(ValueError): parse_meminfo("MemTotal: 0 kB")
    def test_thresholds(self):
        with self.assertRaises(ValueError): classify(30,90,80)
