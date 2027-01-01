import subprocess
import sys
import unittest

class TestSmoke(unittest.TestCase):
    def test_import_and_help(self) -> None:
        r = subprocess.run(
            [sys.executable, "-c", "import sys; sys.path.insert(0, 'src'); from sqlite_local_cli import cli; sys.argv=['sqlite-local', '--help']; cli.main()"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        self.assertEqual(r.returncode, 0, msg=r.stdout + "\n" + r.stderr)
        self.assertTrue("usage:" in r.stdout.lower() or len(r.stdout) > 20, msg=r.stdout)

if __name__ == "__main__":
    unittest.main()
