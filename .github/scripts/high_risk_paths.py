"""Print high=true when any changed file matches a pattern in the high-risk list.

Usage: python3 high_risk_paths.py <patterns file> <changed files list>
"""
import fnmatch
import sys


def load(path):
    with open(path) as f:
        return [line.strip() for line in f if line.strip() and not line.strip().startswith("#")]


patterns = load(sys.argv[1])
changed = load(sys.argv[2])
hits = [f for f in changed if any(fnmatch.fnmatch(f, p) for p in patterns)]
for f in hits:
    print(f"high-risk path: {f}", file=sys.stderr)
print("high=" + ("true" if hits else "false"))
