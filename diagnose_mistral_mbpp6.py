# File: diagnose_mistral_mbpp6.py
import math

print("Diagnosing Mistral Failure on MBPP6")

# --- Plausible Buggy Code from the original `mistral_Self_Debug` run ---
# The model made two mistakes: integer division (4/3=1) and using imprecise Pi.
def solve_buggy(radius):
    return (4 / 3) * 3.14 * (radius ** 3)

# --- The Test Case from `problems.py` ---
test_input = (5,)
expected_output = 523.5987755982989

print("\n1. Running test case against the buggy code...")
actual_output = solve_buggy(*test_input)

# Use math.isclose() for a fair floating-point comparison.
test_passed = math.isclose(actual_output, expected_output, rel_tol=1e-7)

if not test_passed:
    print(f"\nFAILURE DETECTED!")
    print(f"   Expected Output: {expected_output}")
    print(f"   Actual Output:   {actual_output}")
    print(f"   DIAGNOSIS: The actual output is not close to the expected value.")
    print("   The cause is likely integer division (4/3) and/or using an imprecise value for Pi.")
else:
    print("\n DIAGNOSIS: Test unexpectedly passed. The bug is different than assumed.")