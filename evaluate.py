# evaluate.py
import math
import generated_code
from problems import get_problems

def run():
    """Evaluates the auto-generated code and prints pass@2 scores."""
    problems = get_problems()
    results = {}

    print("\n🚀 Starting evaluation of generated code...")
    for strategy_key, problem_map in generated_code.ALL_SOLUTIONS.items():
        passed_count = 0
        print(f"\n--- Evaluating: {strategy_key} ---")
        for pid, func_names in problem_map.items():
            problem = problems[pid]
            passed_at_2 = False
            for func_name in func_names:
                try:
                    func = getattr(generated_code, func_name)
                    is_correct = True
                    for test in problem['tests']:
                        actual = func(*test['input'])
                        expected = test['output']
                        if isinstance(expected, float):
                            if not math.isclose(actual, expected, rel_tol=1e-7):
                                is_correct = False; break
                        elif actual != expected:
                            is_correct = False; break
                    if is_correct:
                        passed_at_2 = True; break
                except Exception:
                    continue
            
            status = "PASS" if passed_at_2 else "FAIL"
            print(f"  Problem {pid}: {status}")
            if passed_at_2:
                passed_count += 1
        results[strategy_key] = f"{passed_count}/{len(problems)}"

    print("\n\nFinal Summary Table (pass@2) ")
    print(f"{'Strategy':<25} | {'Score'}")
    print("-" * 38)
    for strategy, score in results.items():
        print(f"{strategy:<25} | {score}")
          