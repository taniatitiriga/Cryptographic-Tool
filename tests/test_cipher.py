import pytest
import tempfile
import os

from cryptographic_tool.ciphers.rot import encrypt_bytes, decrypt_bytes
from cryptographic_tool.in_out import read_input, write_output
 
 
# ---------------------------------------------------------------------------
# encrypt / decrypt round-trips
# ---------------------------------------------------------------------------
 
def roundtrip(plaintext: bytes, rot: int) -> bytes:
    return decrypt_bytes(encrypt_bytes(plaintext, rot), rot)
 
 
def test_roundtrip_ascii():
    data = b"Hello, world!"
    assert roundtrip(data, 42) == data
 
def test_roundtrip_rot_zero():
    data = b"no change"
    assert roundtrip(data, 0) == data
 
def test_roundtrip_large_rot():
    data = b"big rotation"
    assert roundtrip(data, 99999) == data
 
def test_roundtrip_rot_negative():
    data = b"negative rot"
    assert roundtrip(data, -7) == data
 
def test_roundtrip_all_byte_values():
    data = bytes(range(256))
    assert roundtrip(data, 1000) == data
 
def test_roundtrip_empty():
    assert roundtrip(b"", 13) == b""
 
def test_roundtrip_binary_data():
    data = bytes([0x00, 0xFF, 0x80, 0x01, 0xFE])
    assert roundtrip(data, 7) == data
 
def test_roundtrip_long_string():
    data = b"A" * 10_000
    assert roundtrip(data, 255) == data
 
 
def test_encrypt_changes_data():
    data = b"plaintext"
    assert encrypt_bytes(data, 1) != data
 
def test_encrypt_different_rots_differ():
    data = b"same input"
    assert encrypt_bytes(data, 1) != encrypt_bytes(data, 2)
 
def test_encrypt_rot_256_equals_rot_zero():
    data = b"modulus wrap"
    assert encrypt_bytes(data, 256) == encrypt_bytes(data, 0)
 
 
# ---------------------------------------------------------------------------
# file IO integration
# ---------------------------------------------------------------------------
 
def test_file_roundtrip():
    data = b"file round-trip test"
    rot = 300
 
    with tempfile.TemporaryDirectory() as tmp:
        enc_path = os.path.join(tmp, "enc.bin")
        dec_path = os.path.join(tmp, "dec.bin")
 
        write_output(encrypt_bytes(data, rot), enc_path)
        enc_data = read_input(enc_path)
        write_output(decrypt_bytes(enc_data, rot), dec_path)
        result = read_input(dec_path)
 
    assert result == data
 
 
def test_file_input_missing_raises():
    with pytest.raises(OSError):
        read_input("/nonexistent/path/file.bin")
 