# run_part3_innovation.py
import ollama
import re
import sys
from problems import get_problems # <-- Make sure problems.py is in the same folder

# --- CONFIGURATION ---
PRIMARY_MODEL = 'llama3'
FALLBACK_MODEL = 'mistral'

def extract_code(response):
    """Robustly extracts code from an LLM response."""
    # First, try to find a fenced code block
    match = re.search(r"```(?:python)?\n(.*?)\n```", response, re.DOTALL)
    if match:
        code_block = match.group(1).strip()
        # Prioritize finding a function definition within the block
        func_match = re.search(r"(def\s+solve.*)", code_block, re.DOTALL)
        if func_match:
            return func_match.group(1)
        return code_block # Fallback to the whole block if no 'def' is found
    # Fallback for code that isn't in a markdown block
    return response.strip()

def run_test(code_string, test_cases):
    """
    Tests code against test cases. 
    Returns True on success, False on any failure.
    """
    try:
        local_scope = {}
        # Provide necessary modules to the execution scope
        exec(code_string, {"string": __import__("string"), "math": __import__("math")}, local_scope)
        solve_function = local_scope.get('solve')
        if not solve_function:
            raise NameError("Function 'solve' not found in generated code.")
        
        for test in test_cases:
            actual = solve_function(*test['input'])
            expected = test['output']
            
            is_correct = False
            if isinstance(expected, float):
                if __import__("math").isclose(actual, expected, rel_tol=1e-7):
                    is_correct = True
            elif actual == expected:
                is_correct = True

            if not is_correct:
                print("   -> Test FAILED. Expected: {exp}, Got: {act}".format(exp=expected, act=actual))
                return False # Logical error
        
        return True # Success: all tests passed
    except Exception as e:
        print("   -> Test FAILED with an error: {err}".format(err=e))
        return False # Syntax/Runtime error

def run_fallback_workflow(pid, description, test_cases):
    """Executes the complete Fallback workflow for a single problem."""
    print("Starting Fallback Workflow for {pid} ".format(pid=pid))
    
    # === [STEP 1] ATTEMPT WITH PRIMARY MODEL (LLAMA3) ===
    print("\n[Step 1] Asking Primary Model ({model}) for a solution...".format(model=PRIMARY_MODEL))
    sys.stdout.flush()
    
    # A simple, generic prompt for solving from scratch
    solve_prompt = """You are a Python programmer. Solve the following problem and provide only the complete Python code for the function in a single markdown code block. Do not include example usage.

Problem:
{problem_description}
""".format(problem_description=description)

    try:
        response_primary = ollama.chat(model=PRIMARY_MODEL, messages=[{'role': 'user', 'content': solve_prompt}])
        primary_code = extract_code(response_primary['message']['content'])
        print("Received Initial Code from {model}:".format(model=PRIMARY_MODEL))
        print(primary_code)

        print("\n[Step 2] Testing the initial code from {model}...".format(model=PRIMARY_MODEL))
        is_correct = run_test(primary_code, test_cases)

        if is_correct:
            print("\nWORKFLOW COMPLETE for {pid}: SUCCESS with the primary model!".format(pid=pid, model=PRIMARY_MODEL))
            return # End of this problem, success!
        else:
             print("\n[Step 3] Primary model's code FAILED. Proceeding to Fallback Model ({model})...".format(model=FALLBACK_MODEL))

    except Exception as e:
        print(" Error during initial generation: {error}".format(error=e))
        print("\n[Step 3] Primary model FAILED to generate. Proceeding to Fallback Model ({model})...".format(model=FALLBACK_MODEL))

    # === [STEP 2] ATTEMPT WITH FALLBACK MODEL (MISTRAL) ===
    print("   Waiting for {model} to generate a new solution... (This may take several minutes)".format(model=FALLBACK_MODEL))
    sys.stdout.flush()

    try:
        # We use the EXACT SAME prompt for the fallback model
        response_fallback = ollama.chat(model=FALLBACK_MODEL, messages=[{'role': 'user', 'content': solve_prompt}])
        fallback_code = extract_code(response_fallback['message']['content'])
        print(" Received New Code from {model}:".format(model=FALLBACK_MODEL))
        print(fallback_code)

        # === [STEP 3] FINAL VERIFICATION ===
        print("\n[Step 4] Verifying the new code from {model}...".format(model=FALLBACK_MODEL))
        is_correct_final = run_test(fallback_code, test_cases)

        print("\n--- WORKFLOW COMPLETE for {pid} ---".format(pid=pid))
        if is_correct_final:
            print("Final Result: SUCCESS! The Fallback strategy worked.")
        else:
            print("Final Result: FAILURE. The code from the Fallback Model was also incorrect.")

    except Exception as e:
        print("Error during fallback attempt with {model}: {error}".format(model=FALLBACK_MODEL, error=e))

# This is the main part of the script that runs the experiment.
if __name__ == "__main__":
    # This calls the get_problems function to get the dictionary of problems.
    all_problems = get_problems()
    
    # A list of problems where Llama3 is likely to fail, forcing the fallback.
    problems_to_test = ['HE1', 'HE2','HE3', 'HE4', 'MBPP6', 'MBPP7', 'MBPP8', 'MBPP9', 'MBPP10']
    
    for i, pid in enumerate(problems_to_test):
        if i > 0:
            print("\n" + "="*50 + "\n") # Add a separator between problem runs
        
        # This correctly gets the data for the current problem from the dictionary.
        problem_data = all_problems[pid]
        
        run_fallback_workflow(
            pid=pid,
            description=problem_data['description'],
            test_cases=problem_data['tests']
        )