def decrypt_message(ciphertext: list, private_key: tuple) -> str:
    """Decrypts a list of cipher integers back into a string."""
    d, n = private_key
    # Decrypt integers, then convert back to characters
    plain = [chr(pow(char, d, n)) for char in ciphertext]
    return "".join(plain)