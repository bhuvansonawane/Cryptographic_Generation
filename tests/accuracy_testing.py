import pandas as pd
from src.rsa_simulation import RSASimulator
from src.encryption import encrypt_message
from src.decryption import decrypt_message

def test_rsa_accuracy(num_tests: int = 100, output_csv: str = "reports/accuracy_results.csv"):
    """Tests the RSA simulation across multiple prime pairs to ensure 100% accuracy."""
    print(f"\n--- Running Accuracy Testing ({num_tests} iterations) ---")
    
    results = []
    successful_tests = 0
    test_message = "Testing RSA System 123!"
    
    for i in range(num_tests):
        try:
            rsa = RSASimulator(bit_length=64) # Smaller bits for faster mass-testing
            keys = rsa.generate_keys()
            
            ciphertext = encrypt_message(test_message, keys["public_key"])
            decrypted_message = decrypt_message(ciphertext, keys["private_key"])
            
            is_match = (test_message == decrypted_message)
            if is_match:
                successful_tests += 1
                
            results.append({
                "Test_ID": i + 1,
                "n": keys["n"],
                "phi_n": keys["phi_n"],
                "e": keys["e"],
                "d": keys["d"],
                "Success": is_match
            })
        except Exception as e:
            results.append({"Test_ID": i + 1, "Success": False, "Error": str(e)})

    accuracy = (successful_tests / num_tests) * 100
    
    df = pd.DataFrame(results)
    df.to_csv(output_csv, index=False)
    print(f"Testing Complete. Accuracy: {accuracy}%. Saved to {output_csv}")
    return accuracy