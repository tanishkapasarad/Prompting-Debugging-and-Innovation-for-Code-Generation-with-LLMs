# File: verify_fix_mistral_mbpp6.py
import ollama
import re
import math

# --- 1. The Improved Prompt with a Debugging Hint ---
problem_description = "Create a function `solve(radius)` that finds the volume of a sphere given its `radius`."
improved_prompt = f"""
You are a cautious programmer. First, solve the Python problem. Second, mentally test your code with edge cases. Finally, provide only the final, correct Python code for the function in a single markdown code block. Do not include example usage.

Problem: {problem_description}

**Debugging Hint:** Implement the formula V = (4/3) * π * r³. Use `math.pi` for high precision and ensure you use floating-point division (e.g., `4.0/3.0`).
"""

# --- 2. The Test Case that Previously Failed ---
test_input = (5,)
expected_output = 523.5987755982989

def extract_python_code(response):
    """More robustly extracts Python code from an LLM response."""
    match = re.search(r"```(?:python)?\n(.*?)```", response, re.DOTALL)
    if match:
        code = match.group(1).strip()
        func_match = re.search(r"(def\s+solve.*)", code, re.DOTALL)
        if func_match:
            return func_match.group(1)
    
    func_match = re.search(r"(def\s+solve.*)", response, re.DOTALL)
    if func_match:
        return func_match.group(1)
        
    return "raise ValueError('Code extraction failed')"

def run_verification():
    """Generates a new solution with the improved prompt and tests it."""
    print("--- Verifying Fix for Mistral on MBPP6 ---")
    print("1. Sending improved prompt to Ollama (mistral)...")
    
    try:
        response = ollama.chat(model='mistral', messages=[{'role': 'user', 'content': improved_prompt}])
        new_code = extract_python_code(response['message']['content'])

        print("\n2. Received new code from LLM:")
        print("---------------------------------")
        print(new_code)
        print("---------------------------------")

        # Define the scope for the exec function
        local_scope = {}
        # THE FIX: Pass the 'math' module into the GLOBAL scope for the exec'd code.
        global_scope = {'math': math}
        exec(new_code, global_scope, local_scope)
        solve_function = local_scope.get('solve')

        if not solve_function:
            raise NameError("Function 'solve' was not defined in the generated code.")

        print("\n3. Running test case...")
        actual_output = solve_function(*test_input)
        
        if math.isclose(actual_output, expected_output, rel_tol=1e-7):
            print(f"\nFIX VERIFIED: Test passed!")
            print(f"   Input: {test_input[0]}, Output: {actual_output}, Expected: {expected_output}")
        else:
            print(f"\n FIX FAILED: Test did not pass.")
            print(f"   Input: {test_input[0]}, Output: {actual_output}, Expected: {expected_output}")

    except Exception as e:
        print(f"\nAn error occurred during verification: {e}")

if __name__ == "__main__":
    run_verification()