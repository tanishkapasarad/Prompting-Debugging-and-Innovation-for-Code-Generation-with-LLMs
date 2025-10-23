# run_experiment.py
import generate_solutions
import os
# We REMOVE 'import evaluate' from the top of the file.

if __name__ == "__main__":
    # --- Step 1: Generate all the code using Ollama ---
    # This will create the 'generated_code.py' file.
    print("STEP 1: Starting code generation...")
    generate_solutions.run()
    print("STEP 1: Code generation complete.")

    # --- Step 2: Evaluate the generated code ---
    if os.path.exists("generated_code.py"):
        print("\nSTEP 2: Starting evaluation...")
        # We IMPORT evaluate here, only after we know the file exists.
        import evaluate
        evaluate.run()
        print("STEP 2: Evaluation complete.")
    else:
        print("\nError: 'generated_code.py' was not created. Cannot run evaluation.")