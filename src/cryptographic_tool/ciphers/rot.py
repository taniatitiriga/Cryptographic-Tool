BYTE_MASK = 0xFF

def encrypt_bytes(data: bytes, r: int) -> bytes:
    """Rotate with value r."""
    rot = r & BYTE_MASK
    return bytes(((b + rot) & BYTE_MASK) for b in data)

def decrypt_bytes(data: bytes, r: int) -> bytes:
    """Rotate back to initial value."""
    rot = (-r) & BYTE_MASK
    return encrypt_bytes(data, rot)

