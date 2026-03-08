def naive_pow(base: int, exp: int, mod: int) -> int:
    """Method A: Naive modular exponentiation (Iterative multiplication)."""
    result = 1
    for _ in range(exp):
        result = (result * base) % mod
    return result

def recursive_pow(base: int, exp: int, mod: int) -> int:
    """Method B: Recursive fast modular exponentiation."""
    if exp == 0:
        return 1
    half = recursive_pow(base, exp // 2, mod)
    half = (half * half) % mod
    if exp % 2 != 0:
        half = (half * base) % mod
    return half

def binary_pow(base: int, exp: int, mod: int) -> int:
    """Method C: Iterative binary exponentiation."""
    result = 1
    base = base % mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        exp = exp >> 1
        base = (base * base) % mod
    return result

def builtin_pow(base: int, exp: int, mod: int) -> int:
    """Method D: Python built-in exponentiation."""
    return pow(base, exp, mod)