FLAG = "KEY{xxxxx_xxxxx_xxxx_xxxxxxxx}"

def fibonacci(n, start):
    a, b = start[0], start[1]
    fib = [a, b]
    for _ in range(2, n):
        a, b = b, (a + b) % 256
        fib.append(b)
    return fib

def encrypt_flag(flag):
    # Cyber Dacha Conf Date
    fib_start = (21, 8)
    cucumbers = fibonacci(len(flag), fib_start)
    encrypted = []
    for i, char in enumerate(flag):
        cucumber = (cucumbers[i] ^ 0xC0) & 0xFF
        encrypted_byte = (ord(char) + cucumber) % 256
        encrypted.append(f"{encrypted_byte:02X}")

    return "".join(encrypted)

def decrypt_flag(encrypted_hex):
    # Convert hex string to bytes
    encrypted_bytes = []
    for i in range(0, len(encrypted_hex), 2):
        encrypted_bytes.append(int(encrypted_hex[i:i+2], 16))
    
    # Generate the same fibonacci sequence
    fib_start = (21, 8)
    cucumbers = fibonacci(len(encrypted_bytes), fib_start)
    
    # Reverse the encryption process
    decrypted = []
    for i, encrypted_byte in enumerate(encrypted_bytes):
        cucumber = (cucumbers[i] ^ 0xC0) & 0xFF
        # Reverse: encrypted_byte = (ord(char) + cucumber) % 256
        original_char = (encrypted_byte - cucumber) % 256
        decrypted.append(chr(original_char))
    
    return "".join(decrypted)

if __name__ == "__main__":
    encrypted_flag = encrypt_flag(FLAG)
    print(f"Encrypted key: {encrypted_flag}")
    
    # Test decryption
    decrypted = decrypt_flag("200D3660E520CB03EB68A6BF7040869C88506390002417067A558F083454")
    print(f"Decrypted key: {decrypted}")

#Encrypted key: 200D3660E520CB03EB68A6BF7040869C88506390002417067A558F083454