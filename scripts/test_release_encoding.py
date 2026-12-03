"""Regression coverage for the release validator under an ASCII locale."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


class ReleaseEncodingTests(unittest.TestCase):
    def test_validator_does_not_use_locale_default(self):
        root = Path(__file__).resolve().parents[1]
        env = {**os.environ, 'LC_ALL': 'C', 'PYTHONCOERCECLOCALE': '0', 'PYTHONUTF8': '0'}
        result = subprocess.run(
            [sys.executable, '-X', 'warn_default_encoding', '-W', 'error::EncodingWarning',
             '-B', str(root / 'scripts/validate_release.py')],
            cwd=root, env=env, capture_output=True, timeout=30, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr.decode('utf-8', errors='replace'))
        self.assertTrue(json.loads(result.stdout)['valid'])


if __name__ == '__main__':
    unittest.main()
