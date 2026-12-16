"""bench/run.py's own files live where no other local account can read or replace them."""

import importlib.util
import os
import stat
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_run():
    spec = importlib.util.spec_from_file_location("bench_run", ROOT / "bench" / "run.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class BenchTempFiles(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.old = os.environ.get("TMPDIR")
        os.environ["TMPDIR"] = self.tmp.name
        tempfile.tempdir = None
        self.addCleanup(self.restore)

    def restore(self):
        if self.old is None:
            os.environ.pop("TMPDIR", None)
        else:
            os.environ["TMPDIR"] = self.old
        tempfile.tempdir = None

    def test_the_work_directory_is_private_and_unpredictable(self):
        run = load_run()
        a, b = run.private_workdir(), run.private_workdir()
        self.assertNotEqual(a, b)
        self.assertTrue(a.startswith(self.tmp.name))
        self.assertEqual(stat.S_IMODE(os.stat(a).st_mode), 0o700)
        self.assertFalse(a.startswith("/tmp/screenshot-bench-clipboard-"))

    def test_the_default_records_file_is_new_and_private(self):
        run = load_run()
        out = run.default_out("abc123")
        self.assertTrue(out.startswith(self.tmp.name))
        self.assertEqual(stat.S_IMODE(os.stat(out).st_mode), 0o600)
        self.assertNotEqual(out, run.default_out("abc123"))


if __name__ == "__main__":
    unittest.main()
