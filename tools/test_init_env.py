"""Offline regression tests for the local configuration bootstrap."""

import contextlib
import io
import os
from pathlib import Path
import stat
import tempfile
import unittest

from init_env import initialize


class EnvironmentSetupTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / ".env.example"
        self.target = self.root / ".env"

    def run_setup(self):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return initialize(self.root)

    def test_missing_template(self):
        self.assertEqual(self.run_setup(), 1)
        self.assertFalse(self.target.exists())

    def test_copy_and_posix_permissions(self):
        fixture = b"YOUTUBE_API_KEY=placeholder\n"
        self.source.write_bytes(fixture)
        self.assertEqual(self.run_setup(), 0)
        self.assertEqual(self.target.read_bytes(), fixture)
        if os.name == "posix":
            self.assertEqual(stat.S_IMODE(self.target.stat().st_mode), 0o600)

    def test_existing_file_unchanged(self):
        self.source.write_bytes(b"placeholder\n")
        self.target.write_bytes(b"existing local config\n")
        self.assertEqual(self.run_setup(), 0)
        self.assertEqual(self.target.read_bytes(), b"existing local config\n")

    def test_dangling_symlink_is_not_followed(self):
        missing = self.root / "uncreated"
        self.source.write_bytes(b"placeholder\n")
        try:
            self.target.symlink_to(missing)
        except (NotImplementedError, OSError):
            self.skipTest("Symlinks unavailable")
        self.assertEqual(self.run_setup(), 0)
        self.assertTrue(self.target.is_symlink())
        self.assertFalse(missing.exists())


if __name__ == "__main__":
    unittest.main()
