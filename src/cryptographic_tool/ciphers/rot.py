BYTE_SIZE = 0xFF

def encrypt_bytes(data: bytes, r: int) -> bytes:
    """Rotate bytes with value r."""
    rot = r & BYTE_SIZE
    return bytes(((b + rot) & BYTE_SIZE) for b in data)

def decrypt_bytes(data: bytes, r: int) -> bytes:
    """Rotate bytes back to initial value."""
    rot = (-r) & BYTE_SIZE
    return encrypt_bytes(data, rot)

