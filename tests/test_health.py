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

    def test_invalid_load(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from health import snapshot
        with TemporaryDirectory() as d:
            proc=Path(d)
            (proc/"meminfo").write_text("MemTotal: 1000 kB\nMemAvailable: 500 kB\n")
            for value in ("nan","inf","-1"):
                (proc/"loadavg").write_text(value+" 0 0")
                with self.assertRaises(ValueError): snapshot(proc=proc)

    def test_fixture_snapshot(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from health import snapshot
        with TemporaryDirectory() as d:
            proc=Path(d)
            (proc/"meminfo").write_text("MemTotal: 1000 kB\nMemAvailable: 500 kB\n")
            (proc/"loadavg").write_text("0.25 0.50 0.75")
            result=snapshot(proc=proc,filesystem=proc)
            self.assertEqual(result["metrics"]["memory_percent"],50.0)
            self.assertEqual(result["metrics"]["load_1m"],0.25)
