import os
from src.rsa_simulation import RSASimulator
from src.encryption import encrypt_message
from src.decryption import decrypt_message
from tests.accuracy_testing import test_rsa_accuracy
from tests.benchmarking import run_benchmarks
from tests.visualization import generate_benchmark_chart

def setup_folders():
    """Creates required directories if they don't exist."""
    for folder in ["reports", "screenshots", "docs"]:
        os.makedirs(folder, exist_ok=True)

def main():
    setup_folders()
    print("==============================================")
    print(" CRYPTOGRAPHIC KEY GENERATION SIMULATION")
    print("==============================================")
    
    # 1. RSA Single Demo
    print("\n[1] Running Single RSA Encryption Demo...")
    rsa = RSASimulator(bit_length=128)
    keys = rsa.generate_keys()
    
    message = "Hello Secure World"
    print(f"Original Message: '{message}'")
    
    ciphertext = encrypt_message(message, keys["public_key"])
    print(f"Ciphertext (first 3 blocks): {ciphertext[:3]}...")
    
    decrypted = decrypt_message(ciphertext, keys["private_key"])
    print(f"Decrypted Message: '{decrypted}'")
    
    # 2. Automated Accuracy Testing
    print("\n[2] Running Automated Accuracy Testing...")
    test_rsa_accuracy(100)
    
    # 3. Performance Benchmarking
    print("\n[3] Running Performance Benchmarks...")
    run_benchmarks()
    
    # 4. Data Visualization
    print("\n[4] Generating Visualizations...")
    generate_benchmark_chart()
    
    print("\nAll tasks completed successfully!")

if __name__ == "__main__":
    main()