"""Verify oneliner.py: it must run to completion and print a living world."""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
r = subprocess.run([sys.executable, "oneliner.py"], cwd=here,
                   capture_output=True, timeout=30)
assert r.returncode == 0, f"exit {r.returncode}: {r.stderr.decode(errors='replace')[:500]}"
assert len(r.stdout) > 1000, f"output too short: {len(r.stdout)} bytes"
assert b"100 generations" in r.stdout, "missing final census line"
assert b"133 cells alive" in r.stdout, "seed 7 must end with 133 cells alive"
print(f"OK: exit 0, {len(r.stdout)} bytes of output, census line present")
