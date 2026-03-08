def encrypt_message(message: str, public_key: tuple) -> list:
    """Encrypts a string message using the RSA public key."""
    e, n = public_key
    # Convert string characters to integers, then encrypt
    cipher = [pow(ord(char), e, n) for char in message]
    return cipher