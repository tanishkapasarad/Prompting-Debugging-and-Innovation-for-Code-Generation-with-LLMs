# File: verify_fix_llama_he1.py
import ollama
import re

# --- The Improved Prompt with a Debugging Hint ---
problem_description = "Create a function `solve(nums)` that takes a list of numbers `nums` and returns their sum."
improved_prompt = f"""
Solve the following Python problem. Think step-by-step, then provide only the complete Python code for the function in a single markdown code block. Do not include example usage.

Problem: {problem_description}

**Debugging Hint:** The final output must be a single, standalone Python function named `solve`. Do not wrap your code in a class or any other structure.
"""

# --- The Same Test Case ---
test_input = ([1, 2, 3],)
expected_output = 6

def extract_python_code(response):
    match = re.search(r"```python\n(def\s+solve.*?)\n```", response, re.DOTALL)
    if match: return match.group(1).strip()
    return "def solve(*args, **kwargs):\n    raise ValueError('Code extraction failed')"

def run_fix():
    print("Applying Prompt-Based Fix for Llama 3 on HE1 ")
    print("1. Sending improved prompt to Ollama (llama3)...")
    try:
        response = ollama.chat(model='llama3', messages=[{'role': 'user', 'content': improved_prompt}])
        new_code = extract_python_code(response['message']['content'])

        print("\n2. Received new, corrected code from LLM:")
        print("---------------------------------")
        print(new_code)
        print("---------------------------------")

        local_scope = {}
        exec(new_code, {}, local_scope)
        solve_function = local_scope['solve']

        print("\n3. Re-running the test case on the new code...")
        actual_output = solve_function(*test_input)
        
        if actual_output == expected_output:
            print(f"\nFIX VERIFIED: Test passed!")
        else:
            print(f"\n FIX FAILED: Test did not pass.")
        print(f"   Input: {test_input[0]}, Output: {actual_output}, Expected: {expected_output}")

    except Exception as e:
        print(f"\nAn error occurred during verification: {e}")

if __name__ == "__main__":
    run_fix()