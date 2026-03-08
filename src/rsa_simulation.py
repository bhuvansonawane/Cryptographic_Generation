import math
from src.prime_generator import generate_large_prime

class RSASimulator:
    def __init__(self, bit_length: int = 128):
        self.bit_length = bit_length
        self.public_key = None
        self.private_key = None

    def generate_keys(self):
        """Generates public and private RSA key pairs."""
        p = generate_large_prime(self.bit_length)
        q = generate_large_prime(self.bit_length)
        
        n = p * q
        phi_n = (p - 1) * (q - 1)
        
        # Choose e
        e = 65537
        if math.gcd(e, phi_n) != 1:
            e = 3
            while math.gcd(e, phi_n) != 1:
                e += 2
                
        # Choose d (modular inverse of e mod phi_n)
        d = pow(e, -1, phi_n)
        
        self.public_key = (e, n)
        self.private_key = (d, n)
        
        return {
            "p": p, "q": q, "n": n, "phi_n": phi_n, "e": e, "d": d,
            "public_key": self.public_key, "private_key": self.private_key
        }