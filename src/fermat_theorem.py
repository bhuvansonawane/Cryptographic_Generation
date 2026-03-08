def check_fermat(a: int, p: int) -> bool:
    """
    Demonstrates Fermat's Little Theorem: a^(p-1) % p == 1
    Requires p to be prime and 'a' not divisible by p.
    """
    if a % p == 0:
        raise ValueError("Base 'a' must not be divisible by prime 'p'.")
    result = pow(a, p - 1, p)
    return result == 1