import math

def check_euler(a: int, n: int) -> bool:
    """
    Demonstrates Euler's Theorem: a^phi(n) % n == 1
    Requires 'a' and 'n' to be coprime.
    """
    if math.gcd(a, n) != 1:
        raise ValueError("Base 'a' and modulus 'n' must be coprime.")
    
    # Calculate Euler's Totient for n (inefficient for large n, used for demo)
    phi_n = sum(1 for i in range(1, n + 1) if math.gcd(i, n) == 1)
    
    result = pow(a, phi_n, n)
    return result == 1