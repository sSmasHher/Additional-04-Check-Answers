import math
import subprocess
import sys
cases = [
    ("3 4 5\n", [4, 3, 2.4]),
    ("5 5 6\n", [4.8, 4.8, 4]),
]
for data, expected in cases:
    result = subprocess.run(["./solution"], input=data, text=True,
                            capture_output=True, timeout=5)
    try:
        actual = [float(value) for value in result.stdout.split()]
    except ValueError:
        actual = []
    correct = (result.returncode == 0 and len(actual) == len(expected)
               and all(math.isclose(a, b, rel_tol=0, abs_tol=0.00001)
                       for a, b in zip(actual, expected)))
    if not correct:
        print("FAIL input:", data.strip(), "expected:", expected,
              "actual:", actual, "exit:", result.returncode)
        sys.exit(1)
    print("PASS input:", data.strip(), "actual:", actual)

