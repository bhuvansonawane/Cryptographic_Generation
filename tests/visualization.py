import matplotlib.pyplot as plt
import pandas as pd
import os

def generate_benchmark_chart(csv_path: str = "reports/benchmark_results.csv", output_img: str = "screenshots/benchmark_chart.png"):
    """Generates a line chart comparing the performance of exponentiation algorithms."""
    if not os.path.exists(csv_path):
        print("CSV data not found. Run benchmarks first.")
        return
        
    df = pd.read_csv(csv_path)
    
    plt.figure(figsize=(10, 6))
    plt.plot(df["Exponent Size"], df["Naive (s)"], marker='o', label="Naive O(n)")
    plt.plot(df["Exponent Size"], df["Recursive (s)"], marker='s', label="Recursive O(log n)")
    plt.plot(df["Exponent Size"], df["Binary (s)"], marker='^', label="Binary O(log n)")
    plt.plot(df["Exponent Size"], df["Built-in (s)"], marker='x', label="Built-in pow()")
    
    plt.yscale("log")
    plt.title("Modular Exponentiation Performance Comparison")
    plt.xlabel("Exponent Size")
    plt.ylabel("Execution Time (Seconds, Log Scale)")
    plt.legend()
    plt.grid(True, which="both", ls="--")
    
    plt.savefig(output_img)
    print(f"Chart saved to {output_img}")