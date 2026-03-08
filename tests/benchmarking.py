import time
import pandas as pd
from src.modular_exponentiation import naive_pow, recursive_pow, binary_pow, builtin_pow

def run_benchmarks(output_csv: str = "reports/benchmark_results.csv") -> pd.DataFrame:
    """Compares the execution time of different exponentiation methods."""
    print("\n--- Running Performance Benchmarks ---")
    base = 987654321
    mod = 1000000007
    exponents = [100, 1000, 5000, 10000, 50000]
    
    results = []
    
    for exp in exponents:
        # Method A: Naive
        start = time.perf_counter()
        naive_pow(base, exp, mod)
        time_a = time.perf_counter() - start
        
        # Method B: Recursive
        start = time.perf_counter()
        recursive_pow(base, exp, mod)
        time_b = time.perf_counter() - start
        
        # Method C: Binary
        start = time.perf_counter()
        binary_pow(base, exp, mod)
        time_c = time.perf_counter() - start
        
        # Method D: Built-in
        start = time.perf_counter()
        builtin_pow(base, exp, mod)
        time_d = time.perf_counter() - start
        
        results.append({
            "Exponent Size": exp,
            "Naive (s)": time_a,
            "Recursive (s)": time_b,
            "Binary (s)": time_c,
            "Built-in (s)": time_d
        })
        
    df = pd.DataFrame(results)
    df.to_csv(output_csv, index=False)
    print(f"Benchmarks completed. Saved to {output_csv}")
    return df