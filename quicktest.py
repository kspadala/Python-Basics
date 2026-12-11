
import subprocess
import sys

print("\n================================")
print("       PYTHON QUICK TEST")
print("================================\n")

print("Running Pytest unit tests...\n")

result = subprocess.run(
    [sys.executable, "-m", "pytest", "tests/", "-v"]
)

if result.returncode == 0:
    print("\n================================")
    print(" QUICK TEST PASSED")
    print(" Safe to proceed with Git commit.")
    print("================================\n")
else:
    print("\n================================")
    print(" QUICK TEST FAILED")
    print(" Fix the failures before pushing.")
    print("================================\n")
    sys.exit(1)
